
def analyze_instances(instances):

    warnings = []

    for instance in instances:

        if instance["status"] == "stopped":

            warnings.append(
                instance["name"] + " is stopped. Check whether it is still needed."
            )

    return warnings
