
import boto3

def scan_ebs(region="us-east-1"):
    ec2 = boto3.client("ec2", region_name=region)

    response = ec2.describe_volumes()

    volumes = []

    for volume in response["Volumes"]:
        volumes.append({
            "volume_id": volume["VolumeId"],
            "size_gb": volume["Size"],
            "volume_type": volume["VolumeType"],
            "state": volume["State"],
            "attachments": len(volume["Attachments"])
        })

    return volumes


if __name__ == "__main__":
    results = scan_ebs()

    print("EBS SCAN RESULTS")

    for volume in results:
        print(volume)
