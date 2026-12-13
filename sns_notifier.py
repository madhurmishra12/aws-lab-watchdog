
import os

import boto3
from dotenv import load_dotenv
from botocore.exceptions import ClientError, BotoCoreError

load_dotenv()


def send_notification(message):
    if not message or not isinstance(message, str):
        raise ValueError("Notification message must be a non-empty string.")

    topic_arn = os.getenv("SNS_TOPIC_ARN")

    region = (
        os.getenv("AWS_REGION")
        or os.getenv("AWS_DEFAULT_REGION")
    )

    if not topic_arn:
        raise ValueError(
            "SNS_TOPIC_ARN environment variable is not configured."
        )

    if not region:
        raise ValueError(
            "AWS_REGION environment variable is not configured."
        )

    try:
        sns = boto3.client("sns", region_name=region)

        response = sns.publish(
            TopicArn=topic_arn,
            Subject="AWS Lab Watchdog Alert",
            Message=message
        )

        message_id = response.get("MessageId")

        print("Notification sent successfully!")
        print("Message ID:", message_id)

        return response

    except (ClientError, BotoCoreError) as error:
        raise RuntimeError(
            f"Unable to send SNS notification: {error}"
        ) from error


if __name__ == "__main__":
    print("SNS notification module is ready.")
