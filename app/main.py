
import json
import sqlite3
import logging
import os

try:
    from .database import create_table, save_report
except ImportError:
    from database import create_table, save_report


# Configure logging
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "maintenance.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)


# Function 1: Validate customer complaint
def validate_complaint(complaint):

    if not complaint:
        return False, "Complaint cannot be empty."

    if len(complaint) > 500:
        return False, "Complaint cannot exceed 500 characters."

    return True, "Valid complaint."


# Function 2: Classify maintenance issue
def classify_issue(complaint):

    complaint = complaint.lower()

    issue_keywords = {

        "Electrical": [
            "spark", "wiring", "voltage",
            "circuit", "electric"
        ],

        "Mechanical": [
            "vibration", "noise", "motor",
            "bearing", "gear"
        ],

        "Sensor": [
            "sensor", "detection",
            "temperature reading", "not detecting"
        ]
    }

    scores = {}

    for issue, keywords in issue_keywords.items():

        count = 0

        for word in keywords:

            if word in complaint:
                count += 1

        scores[issue] = count

    highest_score = max(scores.values())

    if highest_score == 0:
        return "Unknown"

    matched_issues = [
        issue
        for issue, score in scores.items()
        if score == highest_score
    ]

    if len(matched_issues) > 1:
        return "Unknown"

    return matched_issues[0]


# Function 3: Assign maintenance priority
def assign_priority(complaint):

    complaint = complaint.lower()

    high_keywords = [
        "fire", "spark", "smoke",
        "overheating", "emergency",
        "critical", "burning"
    ]

    medium_keywords = [
        "noise", "vibration", "leakage",
        "abnormal", "slow", "unstable"
    ]

    if any(word in complaint for word in high_keywords):
        return "High"

    elif any(word in complaint for word in medium_keywords):
        return "Medium"

    else:
        return "Low"


# Function 4: Generate JSON maintenance report
def generate_report(complaint, issue, priority):

    report = {
        "complaint": complaint,
        "issue_type": issue,
        "priority": priority
    }

    return json.dumps(report, indent=4)


# Function 5: Main program with logging and exception handling
def main():

    try:

        logger.info("Maintenance application started.")

        # Create database table
        create_table()

        # Get complaint from user
        customer_complaint = input(
            "Enter your maintenance complaint: "
        ).strip()

        logger.info("New maintenance complaint received.")

        # Validate complaint
        is_valid, message = validate_complaint(
            customer_complaint
        )

        if not is_valid:

            logger.warning("Invalid complaint submitted: %s", message)

            print(message)
            return

        # Classify issue
        issue = classify_issue(customer_complaint)

        # Assign priority
        priority = assign_priority(customer_complaint)

        logger.info(
            "Complaint classified. Issue: %s, Priority: %s",
            issue,
            priority
        )

        # Generate JSON report
        result = generate_report(
            customer_complaint,
            issue,
            priority
        )

        # Save report in database
        save_report(
            customer_complaint,
            issue,
            priority
        )

        logger.info("Maintenance report saved successfully.")

        # Display final result
        print("\n----- Maintenance Agent Result -----")

        print(result)

        print("\nReport saved successfully!")

    except sqlite3.Error as error:

        logger.exception("Database error occurred.")

        print("\nDatabase error:", error)

    except Exception as error:

        logger.exception("Unexpected application error occurred.")

        print("\nUnexpected application error:", error)

    finally:

        logger.info("Maintenance application finished.")


# Program execution starts here
if __name__ == "__main__":
    main()
