
import boto3
from botocore.exceptions import ClientError


def get_ec2_instances(regions=None):
    instances = []

    try:
        if regions is None:
            ec2_global = boto3.client("ec2", region_name="us-east-1")

            regions_response = ec2_global.describe_regions(
                AllRegions=False
            )

            regions = [
                region_info["RegionName"]
                for region_info in regions_response["Regions"]
            ]

        for region in regions:
            ec2 = boto3.client("ec2", region_name=region)

            paginator = ec2.get_paginator("describe_instances")

            for page in paginator.paginate():
                for reservation in page["Reservations"]:
                    for instance in reservation["Instances"]:
                        tags = {
                            tag["Key"]: tag["Value"]
                            for tag in instance.get("Tags", [])
                        }

                        instances.append({
                            "id": instance["InstanceId"],
                            "name": tags.get("Name", "Unnamed"),
                            "status": instance["State"]["Name"],
                            "type": instance["InstanceType"],
                            "region": region,
                            "launch_time": str(instance["LaunchTime"])
                        })

        return instances

    except ClientError as error:
        raise RuntimeError(
            f"Unable to retrieve AWS EC2 information: {error}"
        ) from error


if __name__ == "__main__":
    results = get_ec2_instances()

    for instance in results:
        print(instance)

    print(f"\nTotal EC2 instances found: {len(results)}")
