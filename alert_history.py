import json
import os

HISTORY_FILE = "alert_history.json"


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_history(alerts):
    with open(HISTORY_FILE, "w") as file:
        json.dump(alerts, file, indent=4)


def filter_new_alerts(alerts):
    previous_alerts = load_history()

    new_alerts = [
        alert for alert in alerts
        if alert not in previous_alerts
    ]

    save_history(alerts)

    return new_alerts


if __name__ == "__main__":
    print("Alert history module ready.")
