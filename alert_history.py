
import json
import os

HISTORY_FILE = "alert_history.json"


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def save_history(alerts):
    temporary_file = HISTORY_FILE + ".tmp"

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(alerts, file, indent=4)

    os.replace(temporary_file, HISTORY_FILE)


def filter_new_alerts(alerts):
    previous_alerts = load_history()

    new_alerts = [
        alert for alert in alerts
        if alert not in previous_alerts
    ]

    # Save history only after successful notification.
    return new_alerts


if __name__ == "__main__":
    print("Alert history module ready.")
