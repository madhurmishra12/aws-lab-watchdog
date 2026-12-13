
import boto3
from ec2_scanner import scan_ec2
from ebs_scanner import scan_ebs


def detect_waste():

    findings = []

    # Discover enabled AWS regions
    ec2_client = boto3.client("ec2", region_name="us-east-1")

    regions_response = ec2_client.describe_regions(
        AllRegions=False
    )

    regions = [
        region["RegionName"]
        for region in regions_response["Regions"]
    ]

    print("Scanning AWS regions:", regions)

    for region in regions:

        print(f"\nScanning region: {region}")

        # Scan EC2
        instances = scan_ec2(region)

        for instance in instances:
            if instance["state"] == "stopped":
                findings.append({
                    "region": region,
                    "resource": instance["instance_id"],
                    "issue": "EC2 instance is stopped",
                    "recommendation": "Review whether this instance is still needed"
                })

        # Scan EBS
        volumes = scan_ebs(region)

        for volume in volumes:
            if volume["state"] == "available":
                findings.append({
                    "region": region,
                    "resource": volume["volume_id"],
                    "issue": "EBS volume is unattached",
                    "recommendation": "Review whether this volume is still needed"
                })

    return findings


if __name__ == "__main__":

    results = detect_waste()

    print("\nAWS WASTE DETECTION RESULTS")

    if not results:
        print("No potential waste detected.")

    for finding in results:
        print("\nRegion:", finding["region"])
        print("Resource:", finding["resource"])
        print("Issue:", finding["issue"])
        print("Recommendation:", finding["recommendation"])
