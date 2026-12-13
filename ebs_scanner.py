
import boto3
from botocore.exceptions import ClientError


def scan_ebs(region="us-east-1"):
    volumes = []

    try:
        ec2 = boto3.client("ec2", region_name=region)

        paginator = ec2.get_paginator("describe_volumes")

        for page in paginator.paginate():
            for volume in page["Volumes"]:
                volumes.append({
                    "volume_id": volume["VolumeId"],
                    "size_gb": volume["Size"],
                    "volume_type": volume["VolumeType"],
                    "state": volume["State"],
                    "attachments": len(volume.get("Attachments", []))
                })

        return volumes

    except ClientError as error:
        raise RuntimeError(
            f"Unable to retrieve EBS volumes in {region}: {error}"
        ) from error


if __name__ == "__main__":
    results = scan_ebs()

    print("EBS SCAN RESULTS")

    for volume in results:
        print(volume)

    print(f"\nTotal EBS volumes found: {len(results)}")
