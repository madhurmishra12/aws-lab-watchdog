
import boto3
from botocore.exceptions import ClientError

from alert_manager import generate_alerts
from alert_history import filter_new_alerts, save_history
from sns_notifier import send_notification
from app_logger import log_scan, log_error

from aws_scanner import get_ec2_instances
from ebs_scanner import scan_ebs
from cost_analyzer import analyze_cost


def display_ec2(instances, stopped_instances, region):
    print("\n1. EC2 INSTANCES")
    print("-" * 40)

    if not instances:
        print("No EC2 instances found.")
        return

    for instance in instances:
        instance_id = instance["id"]
        state = instance["status"]

        print(f"ID: {instance_id} | State: {state}")

        if state == "stopped":
            stopped_instances.append(f"{instance_id} ({region})")
            log_scan(
                f"Stopped EC2 detected: {instance_id} in {region}"
            )


def display_ebs(volumes, unattached_volumes, region):
    print("\n2. EBS VOLUMES")
    print("-" * 40)

    if not volumes:
        print("No EBS volumes found.")
        return

    for volume in volumes:
        volume_id = volume["volume_id"]
        state = volume["state"]

        print(
            f"ID: {volume_id} | State: {state} "
            f"| Size: {volume['size_gb']} GiB"
        )

        if state == "available":
            unattached_volumes.append(f"{volume_id} ({region})")
            log_scan(
                f"Unattached EBS volume detected: {volume_id} in {region}"
            )


def main():
    print("=" * 45)
    print("          AWS LAB WATCHDOG")
    print("=" * 45)

    log_scan("Watchdog scan started.")

    stopped_instances = []
    unattached_volumes = []

    try:
        ec2_global = boto3.client("ec2", region_name="us-east-1")

        regions_response = ec2_global.describe_regions(
            AllRegions=False
        )

        regions = [
            region_info["RegionName"]
            for region_info in regions_response["Regions"]
        ]

        print("\nEnabled AWS regions:", len(regions))

        all_instances = get_ec2_instances(regions)

        for region in regions:
            print(f"\nREGION: {region}")
            print("=" * 45)

            log_scan(f"Scanning region: {region}")

            region_instances = [
                instance
                for instance in all_instances
                if instance["region"] == region
            ]

            display_ec2(
                region_instances,
                stopped_instances,
                region
            )

            region_volumes = scan_ebs(region)

            display_ebs(
                region_volumes,
                unattached_volumes,
                region
            )

        analyze_cost()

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

        else:
            save_history(all_alerts)

            if all_alerts:
                print(
                    "No new alerts. Duplicate notifications prevented."
                )
                log_scan(
                    "Existing alerts found. Duplicate notification skipped."
                )
            else:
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
