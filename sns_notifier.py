import boto3

SNS_TOPIC_ARN = "arn:aws:sns:ap-south-1:895431265238:aws-lab-watchdog-alerts"

def send_notification(message):
    sns = boto3.client("sns", region_name="ap-south-1")

    response = sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject="AWS Lab Watchdog Alert",
        Message=message
    )

    print("Notification sent successfully!")
    print("Message ID:", response["MessageId"])


if __name__ == "__main__":
    send_notification(
        "Test alert from AWS Lab Watchdog. SNS integration is being configured."
    )
