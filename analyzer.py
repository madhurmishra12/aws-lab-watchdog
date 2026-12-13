
def analyze_instances(instances):
    warnings = []

    for instance in instances:
        status = instance.get("status", "unknown")
        name = instance.get("name", "Unnamed")
        instance_id = instance.get("id", "Unknown ID")
        region = instance.get("region", "Unknown region")

        if status == "stopped":
            warnings.append(
                f"EC2 instance {name} ({instance_id}) in {region} "
                "is stopped. Review whether it is still required."
            )

    return warnings
