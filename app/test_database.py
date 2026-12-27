
import unittest

from app.database import (
    create_table,
    save_report,
    get_reports
)


class TestMaintenanceDatabase(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        create_table()

    def test_save_report(self):
        complaint = "Test motor noise complaint"

        save_report(
            complaint,
            "Mechanical",
            "Medium"
        )

        reports = get_reports()

        self.assertTrue(len(reports) > 0)

        saved_complaints = [
            str(report) for report in reports
        ]

        self.assertTrue(
            any(complaint in report for report in saved_complaints)
        )


if __name__ == "__main__":
    unittest.main()
