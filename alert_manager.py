
def generate_alerts(stopped_instances, unattached_volumes):
    alerts = []

    for instance in stopped_instances:
        alerts.append(
            f"WARNING: EC2 instance {instance} is stopped. "
            "Review whether it is still required."
        )

    for volume in unattached_volumes:
        alerts.append(
            f"WARNING: EBS volume {volume} is unattached. "
            "Review whether it is still required."
        )

    if alerts:
        print("\nAWS WATCHDOG ALERTS")
        print("-" * 35)

        for alert in alerts:
            print(alert)
    else:
        print("\nNo alerts. AWS resources look healthy.")

    return alerts


if __name__ == "__main__":
    generate_alerts(
        stopped_instances=["i-example123"],
        unattached_volumes=["vol-example123"]
    )
