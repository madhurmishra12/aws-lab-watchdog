
import boto3

def scan_ec2(region="us-east-1"):
    ec2 = boto3.client("ec2", region_name=region)

    response = ec2.describe_instances()

    instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            instances.append({
                "instance_id": instance["InstanceId"],
                "instance_type": instance["InstanceType"],
                "state": instance["State"]["Name"],
                "launch_time": str(instance["LaunchTime"])
            })

    return instances


if __name__ == "__main__":
    results = scan_ec2()

    print("EC2 SCAN RESULTS")

    for instance in results:
        print(instance)
