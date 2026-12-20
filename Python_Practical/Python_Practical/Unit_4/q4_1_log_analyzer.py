"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 4 - File Handling & Introduction to NumPy
Question Number: 4.1 - Multi-File Log Analyzer & Report Generator
"""

import collections
import datetime
import re


def generate_sample_log(filename: str = "server.log") -> None:
    lines = [
        "2026-12-01 09:00:01 INFO Server started successfully on port 8080",
        "2026-12-01 09:05:12 INFO Database connection pool initialized",
        "2026-12-01 09:10:44 WARNING High memory usage detected on node 1",
        "2026-12-01 09:12:03 INFO User login successful for user admin",
        "2026-12-01 09:15:20 ERROR Failed to connect to payment gateway",
        "2026-12-01 09:16:00 INFO Retrying payment gateway connection",
        "2026-12-01 09:16:05 INFO Payment gateway connection restored",
        "2026-12-01 09:20:11 WARNING Disk space approaching threshold limit",
        "2026-12-01 09:25:30 INFO Scheduled backup job started",
        "2026-12-01 09:30:45 INFO Scheduled backup job completed successfully",
        "2026-12-01 09:35:18 ERROR Timeout while fetching user profile data",
        "2026-12-01 09:40:22 INFO Cache cleared for module dashboard",
        "2026-12-01 09:45:00 WARNING Slow SQL query detected on orders table",
        "2026-12-01 09:50:10 INFO User logout completed for user admin",
        "2026-12-01 09:55:49 ERROR Null pointer exception in report service",
        "2026-12-01 10:00:00 INFO Health check passed for all services",
        "2026-12-01 10:05:15 INFO New user registration completed",
        "2026-12-01 10:10:30 WARNING API rate limit nearing capacity",
        "2026-12-01 10:15:42 INFO Session cleanup finished successfully",
        "2026-12-01 10:20:00 INFO Server status nominal on port 8080",
    ]
    with open(filename, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


def analyze_log(log_file: str = "server.log", report_file: str = "report.txt", audit_file: str = "audit.txt") -> None:
    with open(log_file, "r", encoding="utf-8") as f:
        content = f.read()
        lines = content.splitlines()

    total_lines = len(lines)
    total_words = len(content.split())
    total_chars = len(content)

    severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    words_list = []

    for line in lines:
        for level in severity_counts:
            if f" {level} " in line:
                severity_counts[level] += 1
        words = re.findall(r"[a-zA-Z]{3,}", line.lower())
        words_list.extend(words)

    top_5_words = collections.Counter(words_list).most_common(5)

    with open(report_file, "w", encoding="utf-8") as rf:
        rf.write("=== Server Log Analysis Report ===\n")
        rf.write(f"Total Lines      : {total_lines}\n")
        rf.write(f"Total Words      : {total_words}\n")
        rf.write(f"Total Characters : {total_chars}\n")
        rf.write(f"Severity Counts  : {severity_counts}\n")
        rf.write("Top 5 Frequent Words:\n")
        for word, count in top_5_words:
            rf.write(f"  - {word}: {count}\n")

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(audit_file, "a", encoding="utf-8") as af:
        af.write(f"[{timestamp}] Analyzed {log_file} -> {report_file}\n")

    print(f"Analysis complete. Check {report_file} and {audit_file}.")


if __name__ == "__main__":
    generate_sample_log()
    analyze_log()
