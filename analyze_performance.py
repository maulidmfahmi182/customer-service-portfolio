"""Analyze synthetic e-commerce customer service cases using Python's standard library."""
import csv
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "sample_customer_service_cases.csv"

with DATA_FILE.open(newline="", encoding="utf-8") as file:
    cases = list(csv.DictReader(file))

if not cases:
    raise SystemExit("No case records found.")

total = len(cases)
resolved = sum(row["case_status"].lower() == "resolved" for row in cases)
escalated = sum(row["escalated"].lower() == "yes" for row in cases)
avg_resolution = mean(float(row["resolution_time_minutes"]) for row in cases)
avg_csat = mean(float(row["csat_score_1_to_5"]) for row in cases)
avg_qa = mean(float(row["qa_score_percent"]) for row in cases)

print("E-COMMERCE CUSTOMER SERVICE PERFORMANCE SUMMARY")
print("-" * 48)
print(f"Total cases:               {total}")
print(f"Resolved cases:            {resolved}")
print(f"Resolution rate:           {resolved / total:.1%}")
print(f"Escalated cases:           {escalated}")
print(f"Escalation rate:           {escalated / total:.1%}")
print(f"Average resolution time:   {avg_resolution:.1f} minutes")
print(f"Average CSAT:              {avg_csat:.2f} / 5")
print(f"Average QA score:          {avg_qa:.1f}%")
print("\nNote: These figures come from fictional sample data for portfolio demonstration.")
