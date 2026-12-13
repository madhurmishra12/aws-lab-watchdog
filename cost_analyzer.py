import boto3
from datetime import date, timedelta
from botocore.exceptions import ClientError

def analyze_cost():
    ce = boto3.client("ce", region_name="us-east-1")

    today = date.today()
    start_date = today.replace(day=1)
    end_date = today + timedelta(days=1)

    try:
        response = ce.get_cost_and_usage(
            TimePeriod={
                "Start": str(start_date),
                "End": str(end_date)
            },
            Granularity="MONTHLY",
            Metrics=["UnblendedCost"],
            GroupBy=[
                {"Type": "DIMENSION", "Key": "SERVICE"}
            ]
        )

        print("\nAWS COST ANALYSIS")
        print("-" * 35)

        for period in response.get("ResultsByTime", []):
            total = period.get("Total", {}).get("UnblendedCost")

            if total:
                print(f"Total AWS Cost: ${float(total['Amount']):.4f} {total['Unit']}")
            else:
                print("Total AWS Cost: No cost data available yet.")

            groups = period.get("Groups", [])

            if not groups:
                print("No service-wise cost data available yet.")
                continue

            for group in sorted(
                groups,
                key=lambda x: float(x["Metrics"]["UnblendedCost"]["Amount"]),
                reverse=True
            ):
                service = group["Keys"][0]
                amount = group["Metrics"]["UnblendedCost"]["Amount"]
                print(f"{service}: ${float(amount):.4f}")

    except ClientError as error:
        print("AWS Error:", error)

if __name__ == "__main__":
    analyze_cost()
