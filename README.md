# AWS Lab Watchdog ☁️

**An AWS infrastructure monitoring and cost-awareness tool built with Python, Boto3, and Streamlit.**

AWS Lab Watchdog helps identify potentially unused AWS resources, review infrastructure, monitor service-level costs, and receive email notifications about detected issues.

This project demonstrates practical skills in AWS infrastructure monitoring, Python automation, cloud cost awareness, and DevOps tooling.

## 🚀 Features

- **Multi-Region EC2 Scanning:** Retrieves EC2 instance information across enabled AWS regions.
- **EBS Monitoring:** Detects unattached EBS volumes.
- **Resource Waste Detection:** Flags stopped EC2 instances and potentially unused storage for review.
- **AWS Cost Analysis:** Retrieves monthly service-level cost information using AWS Cost Explorer.
- **Email Notifications:** Sends alerts through Amazon SNS.
- **Duplicate Alert Prevention:** Maintains local alert history to avoid repeatedly notifying about the same issues.
- **Application Logging:** Records monitoring activity and errors.
- **Web Dashboard:** Provides a Streamlit dashboard to view EC2 infrastructure and resource recommendations.

## 🏗️ Architecture

```text
                  AWS Lab Watchdog
                         |
                  Python Application
                         |
             +-----------+-----------+
             |           |           |
            EC2         EBS     Cost Explorer
          Scanner     Scanner     Analyzer
             |           |           |
             +-----------+-----------+
                         |
                  Waste Detector
                         |
                   Alert Manager
                         |
                  Alert History
                         |
                    Amazon SNS
                         |
                    Email Alert

                  Application Logger
                         |
                    watchdog.log

                Streamlit Dashboard
                         |
                  AWS EC2 Scanner
                         |
                 Infrastructure View
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development and automation |
| Boto3 | AWS service integration |
| Amazon EC2 | Compute resource monitoring |
| Amazon EBS | Storage resource monitoring |
| AWS Cost Explorer | Cost analysis |
| Amazon SNS | Email notifications |
| AWS IAM | Access control and permissions |
| Streamlit | Web dashboard |
| Pandas | Dashboard data presentation |
| Git & GitHub | Version control and project hosting |

## 📁 Project Structure

```text
aws-lab-watchdog/
│
├── aws_watchdog.py       # Main monitoring application
├── aws_scanner.py        # Multi-region AWS EC2 scanner
├── ec2_scanner.py        # EC2 scanning module
├── ebs_scanner.py        # EBS volume scanning module
├── waste_detector.py     # Identifies potentially unused resources
├── cost_analyzer.py      # AWS cost analysis
├── analyzer.py           # EC2 instance analysis
├── alert_manager.py      # Alert generation
├── alert_history.py      # Duplicate alert prevention
├── sns_notifier.py       # Amazon SNS email notifications
├── app_logger.py         # Application logging
├── dashboard.py          # Streamlit web dashboard
├── app.py                # Application module
├── test_aws.py           # AWS connectivity test
│
├── requirements.txt      # Python dependencies
├── .gitignore            # Git exclusion rules
└── README.md
```

## ⚙️ Prerequisites

- Python 3
- An AWS account
- AWS CLI installed
- AWS credentials configured locally
- Appropriate IAM permissions
- An Amazon SNS topic with a confirmed email subscription

## 📥 Installation

### 1. Clone the repository

```bash
git clone https://github.com/madhurmishra12/aws-lab-watchdog.git
cd aws-lab-watchdog
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it in Git Bash:

```bash
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure AWS CLI

```bash
aws configure
```

Enter your AWS credentials and preferred default region when prompted.

Verify your AWS identity:

```bash
aws sts get-caller-identity
```

## 🔐 AWS Configuration

Before running the application:

1. Configure AWS credentials using AWS CLI.
2. Provide the necessary read permissions for EC2, EBS, and AWS Cost Explorer.
3. Allow the application to publish notifications to your SNS topic.
4. Configure your own SNS topic ARN in `sns_notifier.py`.
5. Confirm the SNS email subscription.

Use IAM permissions following the principle of least privilege.

**Security:** Never upload AWS access keys, secret keys, credentials, or other sensitive configuration files to GitHub.

## ▶️ Running the Application

### Run the monitoring application

```bash
python aws_watchdog.py
```

The monitoring application scans AWS resources, analyzes costs, identifies potential resource waste, and sends notifications for newly detected issues.

### Launch the web dashboard

```bash
python -m streamlit run dashboard.py
```

Open the local dashboard in your browser:

```text
http://localhost:8501
```

The current dashboard displays EC2 infrastructure information and resource recommendations.

## 📊 Monitoring and Notifications

The project uses Amazon SNS to send email notifications about newly detected issues.

Application logs are stored locally in:

```text
watchdog.log
```

Alert history is maintained locally in:

```text
alert_history.json
```

Both files are excluded from Git tracking.

## 💡 Important Notes

- Stopped EC2 instances are flagged for review; the application does not automatically terminate them.
- Unattached EBS volumes are flagged for review; the application does not automatically delete them.
- AWS Cost Explorer data may take time to become available.
- Cost Explorer API usage may incur charges.
- AWS resource availability and permissions depend on the configured account and regions.
- This is a learning and portfolio project, not a production-grade monitoring platform.

## 🔮 Future Improvements

- Configurable monthly cost thresholds.
- AWS cost anomaly detection.
- Scheduled monitoring and automated scans.
- Expanded dashboard support for EBS and cost metrics.
- More detailed alert reporting.
- Improved test coverage and error handling.

## 👨‍💻 Author

Developed as a hands-on AWS, Python, and DevOps portfolio project.

**GitHub:** [madhurmishra12](https://github.com/madhurmishra12)

**Repository:** [AWS Lab Watchdog](https://github.com/madhurmishra12/aws-lab-watchdog)
