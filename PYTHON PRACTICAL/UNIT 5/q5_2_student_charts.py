# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import os
import matplotlib
matplotlib.use("Agg")           # save without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

rng = np.random.default_rng(42)
ability = rng.normal(68, 17, size=(24, 1))
df = pd.DataFrame(np.clip(ability + rng.normal(0, 7, size=(24, 5)), 25, 100).round().astype(int), columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 85: return "A"
    if p >= 70: return "B"
    if p >= 55: return "C"
    if p >= 40: return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.head(), "\n")
print("Subject averages:\n", averages, "\n")
print("Grade distribution:\n", grade_counts)
df.to_csv(os.path.join(BASE, "student_data.csv"), index=False)

# (a) Bar chart
colors = ["#3498db", "#e67e22", "#2ecc71", "#9b59b6", "#e74c3c"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
explode = [0.1 if v == grade_counts.max() else 0 for v in grade_counts.values]
fig, ax = plt.subplots(figsize=(7, 7))
wedges, _, _ = ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
                      explode=explode, shadow=True, startangle=90,
                      colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"][:len(grade_counts)])
ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades", loc="best")
ax.set_title("Grade Distribution (%)")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#8e44ad", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
ax.grid(True, linestyle=":", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")