
import re


# TOOL 1: Calculate downtime cost
def calculate_downtime(hours, cost_per_hour):

    if isinstance(hours, bool) or not isinstance(hours, (int, float)):
        raise ValueError("Hours must be a number.")

    if isinstance(cost_per_hour, bool) or not isinstance(cost_per_hour, (int, float)):
        raise ValueError("Cost per hour must be a number.")

    if hours < 0 or cost_per_hour < 0:
        raise ValueError("Values cannot be negative.")

    total_cost = hours * cost_per_hour

    return {
        "tool": "calculate_downtime",
        "hours": hours,
        "cost_per_hour": cost_per_hour,
        "total_downtime_cost": round(total_cost, 2)
    }


# TOOL 2: Estimate repair cost
def estimate_repair_cost(parts_cost, labor_cost):

    if isinstance(parts_cost, bool) or not isinstance(parts_cost, (int, float)):
        raise ValueError("Parts cost must be a number.")

    if isinstance(labor_cost, bool) or not isinstance(labor_cost, (int, float)):
        raise ValueError("Labor cost must be a number.")

    if parts_cost < 0 or labor_cost < 0:
        raise ValueError("Costs cannot be negative.")

    total_cost = parts_cost + labor_cost

    return {
        "tool": "estimate_repair_cost",
        "parts_cost": parts_cost,
        "labor_cost": labor_cost,
        "total_repair_cost": round(total_cost, 2)
    }


# TOOL 3: Generate maintenance summary
def generate_summary(report_text):

    if not isinstance(report_text, str):
        raise ValueError("Report text must be a string.")

    report_text = report_text.strip()

    if not report_text:
        raise ValueError("Report text cannot be empty.")

    if len(report_text) > 5000:
        raise ValueError("Report text cannot exceed 5000 characters.")

    sentences = re.split(r'(?<=[.!?])\s+', report_text)

    summary = " ".join(sentences[:2])

    return {
        "tool": "generate_summary",
        "original_length": len(report_text),
        "summary": summary
    }
