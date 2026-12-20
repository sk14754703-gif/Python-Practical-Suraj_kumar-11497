"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
Question Number: 5.2 - Multi-Chart Student Performance Report
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def assign_grade(pct: float) -> str:
    if pct >= 85:
        return "A"
    elif pct >= 70:
        return "B"
    elif pct >= 55:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"


def main():
    np.random.seed(42)
    subjects = ["Math", "Physics", "Chemistry", "English", "CS"]
    n_students = 25

    data = {f"Student_{i+1}": np.random.randint(35, 100, size=len(subjects)) for i in range(n_students)}
    df = pd.DataFrame.from_dict(data, orient="index", columns=subjects)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(assign_grade)

    # (a) Bar Chart: Average Marks per Subject
    subject_avg = df[subjects].mean()
    plt.figure(figsize=(8, 5))
    bars = plt.bar(subjects, subject_avg, color=["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"])
    for bar in bars:
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1, f"{bar.get_height():.1f}", ha="center")
    plt.title("Average Marks per Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 105)
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("bar_subject_averages.png", dpi=300)
    plt.close()

    # (b) Pie Chart: Grade Distribution
    grade_counts = df["Grade"].value_counts()
    explode = [0.08 if i == 0 else 0 for i in range(len(grade_counts))]
    plt.figure(figsize=(6, 6))
    plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode, startangle=140)
    plt.title("Student Grade Distribution")
    plt.tight_layout()
    plt.savefig("pie_grade_distribution.png", dpi=300)
    plt.close()

    # (c) Histogram: Distribution of Overall Percentages
    plt.figure(figsize=(8, 5))
    plt.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", alpha=0.8)
    plt.title("Distribution of Overall Percentages")
    plt.xlabel("Percentage (%)")
    plt.ylabel("Number of Students")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("hist_percentage_distribution.png", dpi=300)
    plt.close()

    print("Charts saved: bar_subject_averages.png, pie_grade_distribution.png, hist_percentage_distribution.png")


if __name__ == "__main__":
    main()
