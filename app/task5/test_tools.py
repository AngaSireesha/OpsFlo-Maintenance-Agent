
import unittest

from app.task5.tools import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary
)


class TestMaintenanceTools(unittest.TestCase):

    def test_calculate_downtime(self):
        result = calculate_downtime(5, 1000)

        self.assertEqual(
            result["total_downtime_cost"], 5000
        )

    def test_downtime_negative_value(self):
        with self.assertRaises(ValueError):
            calculate_downtime(-5, 1000)

    def test_estimate_repair_cost(self):
        result = estimate_repair_cost(2500, 1500)

        self.assertEqual(
            result["total_repair_cost"], 4000
        )

    def test_repair_negative_value(self):
        with self.assertRaises(ValueError):
            estimate_repair_cost(-2500, 1500)

    def test_generate_summary(self):
        result = generate_summary(
            "Motor failed. Technician inspected it. Replacement required."
        )

        self.assertEqual(
            result["summary"],
            "Motor failed. Technician inspected it."
        )

    def test_empty_summary(self):
        with self.assertRaises(ValueError):
            generate_summary("")


if __name__ == "__main__":
    unittest.main()
