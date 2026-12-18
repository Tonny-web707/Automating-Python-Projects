
from datetime import datetime


def generate_log():
    """Generate a timestamped activity log."""

    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported",
        "Automation script executed successfully"
    ]

    filename = f"log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log successfully written to {filename}")


if __name__ == "__main__":
    generate_log()
