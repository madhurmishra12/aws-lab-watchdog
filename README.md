# ☁️ AWS Lab Watchdog

**An AWS infrastructure monitoring and cost-awareness tool built with Python, Boto3, and Streamlit.**

AWS Lab Watchdog is a Python-based AWS monitoring application that scans infrastructure across enabled AWS regions, identifies potentially unused resources, analyzes service-level costs, and sends email notifications about detected issues.

It also provides an interactive Streamlit dashboard for viewing EC2 and EBS infrastructure and resource recommendations.

This project demonstrates practical skills in AWS, Python automation, cloud monitoring, cost awareness, and DevOps engineering.

## 🚀 Features

- **Multi-Region EC2 Scanning:** Automatically discovers enabled AWS regions and retrieves EC2 instance information.
- **EBS Monitoring:** Identifies unattached EBS volumes.
- **Resource Waste Detection:** Flags stopped EC2 instances and potentially unused storage for review.
- **AWS Cost Analysis:** Retrieves monthly AWS service-level cost information using Cost Explorer.
- **Email Notifications:** Sends notifications through Amazon SNS.
- **Duplicate Alert Prevention:** Maintains local alert history to avoid repeatedly notifying about the same issues.
- **Application Logging:** Records monitoring activity and errors.
- **Interactive Dashboard:** Displays EC2 and EBS infrastructure through Streamlit.
- **Infrastructure Metrics:** Displays total EC2 instances, running instances, stopped instances, total EBS volumes, and unattached EBS volumes.
- **Resource Recommendations:** Highlights potentially unused resources for manual review.
- **Dashboard Caching:** Uses Streamlit caching to reduce repeated AWS API requests.

## 🏗️ Architecture

```text
                  AWS Lab Watchdog
                         |
                  Python Application
                         |
          +--------------+--------------+
          |              |              |
       EC2 Scanner   EBS Scanner   Cost Analyzer
          |              |              |
          +--------------+--------------+
                         |
                  Waste Detector
                         |
                   Alert Manager
                         |
                   Alert History
                         |
                    Amazon SNS
                         |
                    Email Alerts

                  Application Logger
                         |
                    watchdog.log


                 Streamlit Dashboard
                         |
             +-----------+-----------+
             |                       |
         EC2 Scanner             EBS Scanner
             |                       |
             +-----------+-----------+
                         |
                Infrastructure Metrics
                         |
                Resource Recommendations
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
| AWS IAM | Access control |
| Streamlit | Interactive monitoring dashboard |
| Pandas | Data presentation |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
aws-lab-watchdog/
│
├── aws_watchdog.py       # Main monitoring application
├── aws_scanner.py        # Multi-region EC2 scanner
├── ebs_scanner.py        # EBS volume scanner
├── waste_detector.py     # Resource waste detection
├── cost_analyzer.py      # AWS cost analysis
├── analyzer.py           # EC2 instance analysis
├── alert_manager.py      # Alert generation
├── alert_history.py      # Duplicate alert prevention
├── sns_notifier.py       # Amazon SNS notifications
├── app_logger.py         # Application logging
├── dashboard.py          # Streamlit dashboard
├── test_aws.py           # Automated tests
│
├── requirements.txt      # Python dependencies
├── .gitignore            # Git exclusion rules
└── README.md
```

## ⚙️ Prerequisites

- Python 3
- AWS account
- AWS CLI
- Configured AWS credentials
- Appropriate IAM permissions
- Amazon SNS topic with a confirmed email subscription (for notifications)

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

Activate in Git Bash:

```bash
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 🔐 AWS Configuration

### 1. Configure AWS CLI

```bash
aws configure
```

Enter your AWS access key, secret key, default region, and output format.

Verify your identity:

```bash
aws sts get-caller-identity
```

### 2. Configure IAM permissions

The application requires appropriate permissions for:

- EC2 instance and region discovery.
- EBS volume inspection.
- AWS Cost Explorer queries.
- Amazon SNS publishing.

Follow the principle of least privilege when creating IAM policies.

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
SNS_TOPIC_ARN=your_sns_topic_arn
AWS_REGION=ap-south-1
```

Replace the placeholder with your actual SNS topic ARN.

**Security:** Never commit `.env`, AWS credentials, access keys, or secret keys to GitHub.

### 4. Configure SNS

- Create an SNS topic.
- Subscribe your email address.
- Confirm the subscription through the email received.
- Ensure your IAM identity has permission to publish to the topic.

## ▶️ Running the Application

### Run the AWS monitoring application

```bash
python aws_watchdog.py
```

The application scans AWS infrastructure, analyzes resources, evaluates costs, generates alerts, maintains alert history, and sends notifications for newly detected issues.

### Launch the Streamlit dashboard

```bash
python -m streamlit run dashboard.py
```

Open:

```text
http://localhost:8501
```

The dashboard provides:

- EC2 infrastructure information.
- EBS infrastructure information.
- Running and stopped EC2 metrics.
- Total and unattached EBS metrics.
- Resource recommendations.
- Manual refresh functionality.

## 🧪 Testing

Run automated tests using:

```bash
python -m pytest -v
```

The project has successfully passed **11 automated tests** during development.

## 📊 Logging and Alert History

Application logs are stored locally:

```text
watchdog.log
```

Alert history is maintained locally:

```text
alert_history.json
```

These files are excluded from Git tracking.

## ⚠️ Important Notes

- Stopped EC2 instances are flagged for review; they are not automatically terminated.
- Unattached EBS volumes are flagged for review; they are not automatically deleted.
- Cost Explorer data may take time to become available.
- Cost Explorer API usage and other AWS services may incur charges.
- AWS resource visibility depends on IAM permissions and enabled regions.
- The dashboard currently displays EC2 and EBS infrastructure, not Cost Explorer metrics.
- This is a learning and portfolio project, not a production-grade monitoring platform.

## 🔮 Future Improvements

- Configurable monthly cost thresholds.
- AWS cost anomaly detection.
- Scheduled monitoring and automated scans.
- Cost visualization in the dashboard.
- Expanded resource monitoring.
- Improved alert reporting.

## 👨‍💻 Author

Developed as a hands-on AWS, Python, and DevOps portfolio project.

**GitHub:** https://github.com/madhurmishra12

**Repository:** https://github.com/madhurmishra12/aws-lab-watchdog