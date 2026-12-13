import boto3
from datetime import date, timedelta
from botocore.exceptions import ClientError

from alert_manager import generate_alerts
from alert_history import filter_new_alerts, save_history
from sns_notifier import send_notification
from app_logger import log_scan, log_error


def scan_ec2(ec2, stopped_instances, region):
    print("\n1. EC2 INSTANCES")
    print("-" * 40)

    response = ec2.describe_instances()
    count = 0

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            count += 1
            instance_id = instance["InstanceId"]
            state = instance["State"]["Name"]

            print(f"ID: {instance_id} | State: {state}")

            if state == "stopped":
                stopped_instances.append(f"{instance_id} ({region})")
                log_scan(f"Stopped EC2 detected: {instance_id} in {region}")

    if count == 0:
        print("No EC2 instances found.")


def scan_ebs(ec2, unattached_volumes, region):
    print("\n2. EBS VOLUMES")
    print("-" * 40)

    response = ec2.describe_volumes()
    count = 0

    for volume in response["Volumes"]:
        count += 1
        volume_id = volume["VolumeId"]
        state = volume["State"]

        print(f"ID: {volume_id} | State: {state} | Size: {volume['Size']} GiB")

        if state == "available":
            unattached_volumes.append(f"{volume_id} ({region})")
            log_scan(f"Unattached EBS volume detected: {volume_id} in {region}")

    if count == 0:
        print("No EBS volumes found.")


def scan_cost():
    print("\n3. AWS COST ANALYSIS")
    print("-" * 40)

    ce = boto3.client("ce", region_name="us-east-1")
    today = date.today()

    response = ce.get_cost_and_usage(
        TimePeriod={
            "Start": str(today.replace(day=1)),
            "End": str(today + timedelta(days=1))
        },
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"],
        GroupBy=[
            {"Type": "DIMENSION", "Key": "SERVICE"}
        ]
    )

    for period in response.get("ResultsByTime", []):
        total = period.get("Total", {}).get("UnblendedCost")

        if total:
            print(f"Total AWS Cost: ${float(total['Amount']):.4f} {total['Unit']}")
        else:
            print("Total AWS Cost: Not available yet.")

        for group in period.get("Groups", []):
            service = group["Keys"][0]
            amount = group["Metrics"]["UnblendedCost"]["Amount"]
            print(f"{service}: ${float(amount):.4f}")


def main():
    print("=" * 45)
    print("          AWS LAB WATCHDOG")
    print("=" * 45)

    log_scan("Watchdog scan started.")

    stopped_instances = []
    unattached_volumes = []

    try:
        ec2_global = boto3.client("ec2", region_name="us-east-1")
        regions_response = ec2_global.describe_regions(AllRegions=False)

        for region_info in regions_response["Regions"]:
            region = region_info["RegionName"]

            print(f"\nREGION: {region}")
            print("=" * 45)

            log_scan(f"Scanning region: {region}")

            ec2 = boto3.client("ec2", region_name=region)

            scan_ec2(ec2, stopped_instances, region)
            scan_ebs(ec2, unattached_volumes, region)

        scan_cost()

        print("\n4. ALERT CHECK")
        print("-" * 40)

        all_alerts = generate_alerts(
            stopped_instances,
            unattached_volumes
        )

        new_alerts = filter_new_alerts(all_alerts)

        if new_alerts:
            message = (
                "AWS Lab Watchdog detected new issues:\n\n"
                + "\n".join(new_alerts)
            )

            send_notification(message)
            save_history(all_alerts)
            log_scan("SNS notification sent successfully.")

        elif all_alerts:
            print("No new alerts. Duplicate notifications prevented.")
            log_scan("Existing alerts found. Duplicate notification skipped.")

        else:
            save_history([])
            print("No email notification required.")
            log_scan("No AWS resource issues detected.")

    except ClientError as error:
        print("\nAWS ERROR:", error)
        log_error(f"AWS error: {error}")

    except Exception as error:
        print("\nUNEXPECTED ERROR:", error)
        log_error(f"Unexpected error: {error}")

    finally:
        print("\nWATCHDOG SCAN COMPLETED")
        log_scan("Watchdog scan completed.")


if __name__ == "__main__":
    main()
