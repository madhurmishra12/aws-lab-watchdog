
from datetime import datetime

import boto3
from botocore.stub import Stubber

import alert_history
import aws_scanner
import ebs_scanner

from analyzer import analyze_instances
from alert_manager import generate_alerts


# --------------------------------------------------
# EC2 ANALYZER TESTS
# --------------------------------------------------

def test_stopped_instance_generates_warning():
    instances = [
        {
            "id": "i-1234567890",
            "name": "Test-Server",
            "status": "stopped",
            "type": "t2.micro",
            "region": "ap-south-1",
            "launch_time": "2026-12-13"
        }
    ]

    warnings = analyze_instances(instances)

    assert len(warnings) == 1
    assert "Test-Server" in warnings[0]
    assert "stopped" in warnings[0]


def test_running_instance_generates_no_warning():
    instances = [
        {
            "id": "i-1234567890",
            "name": "Test-Server",
            "status": "running",
            "type": "t2.micro",
            "region": "ap-south-1",
            "launch_time": "2026-12-13"
        }
    ]

    assert analyze_instances(instances) == []


def test_empty_instance_list():
    assert analyze_instances([]) == []


def test_missing_instance_name():
    instances = [
        {
            "id": "i-1234567890",
            "status": "stopped",
            "region": "ap-south-1"
        }
    ]

    warnings = analyze_instances(instances)

    assert len(warnings) == 1
    assert "Unnamed" in warnings[0]


# --------------------------------------------------
# ALERT MANAGER TESTS
# --------------------------------------------------

def test_stopped_instance_generates_alert():
    alerts = generate_alerts(
        stopped_instances=["i-123 (ap-south-1)"],
        unattached_volumes=[]
    )

    assert len(alerts) == 1
    assert "i-123" in alerts[0]


def test_unattached_volume_generates_alert():
    alerts = generate_alerts(
        stopped_instances=[],
        unattached_volumes=["vol-123 (ap-south-1)"]
    )

    assert len(alerts) == 1
    assert "vol-123" in alerts[0]


def test_no_resources_generate_no_alerts():
    assert generate_alerts([], []) == []


# --------------------------------------------------
# ALERT HISTORY TESTS
# --------------------------------------------------

def test_save_and_load_alert_history(tmp_path, monkeypatch):
    history_file = tmp_path / "alert_history.json"

    monkeypatch.setattr(
        alert_history,
        "HISTORY_FILE",
        str(history_file)
    )

    alerts = ["Test alert"]

    alert_history.save_history(alerts)

    assert alert_history.load_history() == alerts


def test_filter_new_alerts(tmp_path, monkeypatch):
    history_file = tmp_path / "alert_history.json"

    monkeypatch.setattr(
        alert_history,
        "HISTORY_FILE",
        str(history_file)
    )

    alert_history.save_history(["Existing alert"])

    new_alerts = alert_history.filter_new_alerts([
        "Existing alert",
        "New alert"
    ])

    assert new_alerts == ["New alert"]


# --------------------------------------------------
# AWS EC2 SCANNER TEST
# --------------------------------------------------

def test_get_ec2_instances_with_mocked_aws(monkeypatch):
    ec2 = boto3.client(
        "ec2",
        region_name="ap-south-1"
    )

    with Stubber(ec2) as stubber:
        stubber.add_response(
            "describe_instances",
            {
                "Reservations": [
                    {
                        "Instances": [
                            {
                                "InstanceId": "i-1234567890",
                                "InstanceType": "t2.micro",
                                "LaunchTime": datetime(2026, 12, 13),
                                "State": {
                                    "Code": 80,
                                    "Name": "stopped"
                                },
                                "Tags": [
                                    {
                                        "Key": "Name",
                                        "Value": "Test-Server"
                                    }
                                ]
                            }
                        ]
                    }
                ]
            },
            {}
        )

        monkeypatch.setattr(
            aws_scanner.boto3,
            "client",
            lambda *args, **kwargs: ec2
        )

        instances = aws_scanner.get_ec2_instances(
            ["ap-south-1"]
        )

    assert len(instances) == 1
    assert instances[0]["id"] == "i-1234567890"
    assert instances[0]["name"] == "Test-Server"
    assert instances[0]["status"] == "stopped"
    assert instances[0]["region"] == "ap-south-1"


# --------------------------------------------------
# AWS EBS SCANNER TEST
# --------------------------------------------------

def test_scan_ebs_with_mocked_aws(monkeypatch):
    ec2 = boto3.client(
        "ec2",
        region_name="ap-south-1"
    )

    with Stubber(ec2) as stubber:
        stubber.add_response(
            "describe_volumes",
            {
                "Volumes": [
                    {
                        "VolumeId": "vol-1234567890",
                        "Size": 20,
                        "VolumeType": "gp3",
                        "State": "available",
                        "Attachments": []
                    }
                ]
            },
            {}
        )

        monkeypatch.setattr(
            ebs_scanner.boto3,
            "client",
            lambda *args, **kwargs: ec2
        )

        volumes = ebs_scanner.scan_ebs("ap-south-1")

    assert len(volumes) == 1
    assert volumes[0]["volume_id"] == "vol-1234567890"
    assert volumes[0]["size_gb"] == 20
    assert volumes[0]["volume_type"] == "gp3"
    assert volumes[0]["state"] == "available"
    assert volumes[0]["attachments"] == 0
