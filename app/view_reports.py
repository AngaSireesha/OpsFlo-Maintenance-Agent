
from database import get_reports

# Retrieve all maintenance reports
reports = get_reports()

# Check whether records are available
if not reports:

    print("No maintenance reports found.")

else:

    print("\n========== MAINTENANCE REPORTS ==========")

    # Display table heading
    print("-" * 100)

    print(
        f"{'ID':<5}"
        f"{'COMPLAINT':<35}"
        f"{'ISSUE TYPE':<20}"
        f"{'PRIORITY':<15}"
        f"{'CREATED AT':<25}"
    )

    print("-" * 100)

    # Display each database record
    for report in reports:

        print(
            f"{report[0]:<5}"
            f"{report[1][:32]:<35}"
            f"{report[2]:<20}"
            f"{report[3]:<15}"
            f"{report[4]:<25}"
        )

    print("-" * 100)