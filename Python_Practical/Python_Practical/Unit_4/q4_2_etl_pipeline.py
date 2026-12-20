"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 4 - File Handling & Introduction to NumPy
Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)
"""

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict


def create_sample_csv(filename: str = "students.csv") -> None:
    rows = [
        ["ID", "Name", "Branch", "Score", "Status"],
        [101, "Aarav", "CSE", 88, "Pass"],
        [102, "Diya", "ECE", 76, "Pass"],
        [103, "Kabir", "CSE", 92, "Pass"],
        [104, "Sneha", "ME", 64, "Pass"],
        [105, "Vikram", "ECE", 81, "Pass"],
        [106, "Ananya", "CSE", 95, "Pass"],
        [107, "Rohan", "ME", 55, "Pass"],
        [108, "Priya", "ECE", 89, "Pass"],
        [109, "Karan", "CSE", 42, "Fail"],
        [110, "Neha", "ME", 78, "Pass"],
    ]
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


def run_etl(csv_file: str = "students.csv", threshold: float = 70.0) -> None:
    records = []
    with open(csv_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["Score"] = float(row["Score"])
            records.append(row)

    # Summary statistics per Branch
    grouped = defaultdict(list)
    for r in records:
        grouped[r["Branch"]].append(r["Score"])

    stats = {}
    for branch, scores in grouped.items():
        stats[branch] = {
            "count": len(scores),
            "mean": round(sum(scores) / len(scores), 2),
            "min": min(scores),
            "max": max(scores),
        }

    filtered = [r for r in records if r["Score"] >= threshold]

    # Export JSON
    with open("students.json", "w", encoding="utf-8") as jf:
        json.dump({"summary": stats, "filtered_records": filtered}, jf, indent=2)

    # Export XML
    root = ET.Element("StudentsReport")
    records_el = ET.SubElement(root, "FilteredRecords")
    for r in filtered:
        s_el = ET.SubElement(records_el, "Student")
        for k, v in r.items():
            child = ET.SubElement(s_el, k)
            child.text = str(v)
    tree = ET.ElementTree(root)
    tree.write("students.xml", encoding="utf-8", xml_declaration=True)

    # Export HTML
    html_rows = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    html_content = f"""<!DOCTYPE html>
<html>
<head><title>Filtered Student Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 20px; }}
  table {{ border-collapse: collapse; width: 60%; }}
  th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
  th {{ background-color: #2c3e50; color: white; }}
</style></head>
<body>
  <h2>Students Scoring >= {threshold}</h2>
  <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
    {html_rows}
  </table>
</body></html>"""
    with open("students.html", "w", encoding="utf-8") as hf:
        hf.write(html_content)

    print("ETL completed! Generated: students.json, students.xml, students.html")
    print("Branch Summary Stats:", stats)


if __name__ == "__main__":
    create_sample_csv()
    run_etl()
