# AWS Lab Watchdog

A Python-based AWS monitoring and cost-analysis tool that scans AWS resources, identifies potential resource waste, analyzes service-level costs, and sends email alerts using Amazon SNS.

## Features

- **EC2 Monitoring:** Scans AWS regions and identifies stopped EC2 instances.
- **EBS Monitoring:** Detects unattached EBS volumes.
- **Cost Analysis:** Retrieves monthly AWS service-level cost information using AWS Cost Explorer.
- **Waste Detection:** Identifies potentially unused AWS resources.
- **Email Notifications:** Sends alerts through Amazon SNS.
- **Duplicate Alert Prevention:** Maintains local alert history to avoid repeated notifications.
- **Logging:** Records scan activity and errors in a local log file.

## Architecture

```text
          AWS Lab Watchdog
                  |
          Python Application
                  |
        +---------+---------+
        |         |         |
       EC2       EBS    Cost Explorer
        |         |         |
        +---------+---------+
                  |
            Alert Manager
                  |
            Alert History
                  |
             Amazon SNS
                  |
             Email Alert

          Logging System
                  |
             watchdog.log
```

## Technologies Used

- Python
- Boto3
- Amazon EC2
- Amazon EBS
- AWS Cost Explorer
- Amazon SNS
- AWS IAM
- Git and GitHub

## Project Structure

```text
aws-lab-watchdog/
|
|-- watchdog.py
|-- ec2_scanner.py
|-- ebs_scanner.py
|-- waste_detector.py
|-- cost_analyzer.py
|-- alert_manager.py
|-- alert_history.py
|-- sns_notifier.py
|-- app_logger.py
|-- test_aws.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Prerequisites

- Python 3
- AWS account
- AWS CLI
- Configured AWS credentials
- Appropriate IAM permissions
- An SNS topic with a confirmed email subscription

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd aws-lab-watchdog
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Git Bash:

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure AWS CLI:

```bash
aws configure
```

Verify AWS connectivity:

```bash
aws sts get-caller-identity
```

## Configuration

Before running the application:

1. Configure AWS credentials using AWS CLI.
2. Ensure the IAM identity has the required read permissions for EC2, EBS, and Cost Explorer.
3. Configure permission to publish to your SNS topic.
4. Update the SNS topic ARN in `sns_notifier.py` with your own topic ARN.
5. Confirm the email subscription to the SNS topic.

Never commit AWS access keys, secret keys, or other credentials to GitHub.

## Run the Application

```bash
python watchdog.py
```

The application scans enabled AWS regions, analyzes costs, checks for potential resource waste, and sends email alerts for newly detected issues.

## Logging

Application activity is recorded in:

```text
watchdog.log
```

## Important Notes

- Stopped EC2 instances are flagged for review; they are not automatically deleted.
- Unattached EBS volumes are flagged for review; they are not automatically deleted.
- Cost Explorer data may take time to become available.
- Cost Explorer API requests may incur charges.
- Alert history is stored locally in `alert_history.json`.
- This is a learning and portfolio project, not a production-grade monitoring platform.

## Future Improvements

- Configurable monthly cost thresholds.
- Cost anomaly notifications.
- Persistent alert storage.
- Dashboard for AWS resource monitoring.
- Scheduled automated scans.
- Improved error handling and reporting.

## Author

Developed as a hands-on AWS, Python, and DevOps learning project.
