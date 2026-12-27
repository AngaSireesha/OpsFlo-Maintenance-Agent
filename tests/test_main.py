
import unittest
import json

from app.main import (
    validate_complaint,
    classify_issue,
    assign_priority,
    generate_report
)


class TestMaintenanceAgent(unittest.TestCase):

    # Test 1: Valid complaint
    def test_valid_complaint(self):

        result = validate_complaint("Motor is producing noise")

        self.assertEqual(result[0], True)

    # Test 2: Empty complaint
    def test_empty_complaint(self):

        result = validate_complaint("")

        self.assertEqual(result[0], False)

    # Test 3: Complaint exceeding 500 characters
    def test_long_complaint(self):

        complaint = "a" * 501

        result = validate_complaint(complaint)

        self.assertEqual(result[0], False)

    # Test 4: Electrical classification
    def test_electrical_issue(self):

        result = classify_issue("Spark is coming from machine")

        self.assertEqual(result, "Electrical")

    # Test 5: Mechanical classification
    def test_mechanical_issue(self):

        result = classify_issue("Motor is producing vibration")

        self.assertEqual(result, "Mechanical")

    # Test 6: Sensor classification
    def test_sensor_issue(self):

        result = classify_issue("Sensor is not detecting")

        self.assertEqual(result, "Sensor")

    # Test 7: Unknown classification
    def test_unknown_issue(self):

        result = classify_issue("Machine needs maintenance")

        self.assertEqual(result, "Unknown")

    # Test 8: High priority
    def test_high_priority(self):

        result = assign_priority("Machine is producing smoke")

        self.assertEqual(result, "High")

    # Test 9: Medium priority
    def test_medium_priority(self):

        result = assign_priority("Motor is producing noise")

        self.assertEqual(result, "Medium")

    # Test 10: Low priority
    def test_low_priority(self):

        result = assign_priority("Machine needs inspection")

        self.assertEqual(result, "Low")

    # Test 11: JSON report
    def test_generate_report(self):

        result = generate_report(
            "Spark is coming",
            "Electrical",
            "High"
        )

        data = json.loads(result)

        self.assertEqual(data["complaint"], "Spark is coming")
        self.assertEqual(data["issue_type"], "Electrical")
        self.assertEqual(data["priority"], "High")


if __name__ == "__main__":
    unittest.main()
