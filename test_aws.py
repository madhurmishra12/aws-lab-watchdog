import boto3

ec2 = boto3.client("ec2", region_name="us-east-1")

response = ec2.describe_instances()

print("AWS connection successful!")

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        print(
            instance["InstanceId"],
            instance["State"]["Name"],
            instance["InstanceType"]
        )