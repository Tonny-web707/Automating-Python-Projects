from datetime import datetime


def generate_log(data):
    """Generate a log file containing the supplied entries."""

    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Input must be a list.")

    # STEP 2: Generate today's filename
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write entries into the file
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Display confirmation
    print(f"Log successfully written to {filename}")

    # STEP 5: Return filename
    return filename
