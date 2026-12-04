# ISM2411 Capstone — Finance Analysis
# Author: Ashley Parker
# Date:   December 6th 2026

# Business Questions:
#   1. [Your question 1]
#   2. [Your question 2]
#   3. [Your question 3]

# AI Disclosure: [What, if anything, you used AI for]
# """

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_finance.csv"
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())

# ── 2. CLEAN ──────────────────────────────────────────────────
# Document every decision with a comment explaining WHY.

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Remove duplicate rows
# Reason: duplicate loan records could distort portfolio analysis
df = df.drop_duplicates()

# Fix loan_amount: strip "$" and ",", convert to float
df["loan_amount"] = df["loan_amount"].str.replace("$", "", regex=False)
df["loan_amount"] = df["loan_amount"].str.replace(",", "", regex=False)
df["loan_amount"] = pd.to_numeric(df["loan_amount"])

# Fix profit: strip "$" and ",", convert to float
df["profit"] = df["profit"].str.replace("$", "", regex=False)
df["profit"] = df["profit"].str.replace(",", "", regex=False)
df["profit"] = pd.to_numeric(df["profit"])

# Parse application_date — coerce bad dates to NaT
df["application_date"] = pd.to_datetime(
    df["application_date"], errors="coerce"
)

# Drop rows missing essential application dates
# Reason: cannot analyze loan application timing without a valid date
df = df.dropna(subset=["application_date"])

# Drop rows missing credit_score
# Reason: credit score is essential for analyzing borrower credit quality
df = df.dropna(subset=["credit_score"])

# Drop rows missing region
# Reason: cannot compare loan performance across regions without a region
df = df.dropna(subset=["region"])

# Standardize industry names
# Reason: inconsistent spelling and capitalization split the same industry into separate groups
df["industry"] = df["industry"].str.strip().str.title()

df["industry"] = df["industry"].replace({
    "Constrction": "Construction",
    "Resturants": "Restaurants"
})

print("Clean shape:", df.shape)
# ── 3. DERIVED COLUMNS ────────────────────────────────────────
# Create month and quarter from application_date
# Reason: allows analysis of loan application trends over time
df["month"] = df["application_date"].dt.month
df["quarter"] = df["application_date"].dt.quarter
print("\nShape after derived columns:", df.shape)
print(df[["application_date", "month", "quarter"]].head())
# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
print("\nDescriptive stats (clean):")
print(df.describe())

print("\nLoan Status Counts:")
print(df["loan_status"].value_counts())

print("\nProfit by Industry:")
print(df.groupby("industry")["profit"].sum().sort_values(ascending=False))
# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# Business Question: What is the distribution of loan statuses?

# Analysis
loan_status_counts = df["loan_status"].value_counts()
print("\nLoan Status Distribution:")
print(loan_status_counts)

# Chart
plt.figure(figsize=(8, 5))
loan_status_counts.plot(kind="bar", color="skyblue")
plt.title("Distribution of Loan Statuses")
plt.xlabel("Loan Status")
plt.ylabel("Number of Loans")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/loan_status_distribution.png")
plt.show()

# Finding: Most loans are current, while defaulted and late loans make up a smaller portion of the portfolio.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# Business Question: How does total profit vary across industries?

# Analysis
profit_by_industry = df.groupby("industry")["profit"].sum().sort_values(
    ascending=False
)
print("\nProfit by Industry:")
print(profit_by_industry)

# Chart
plt.figure(figsize=(10, 6))
profit_by_industry.plot(kind="bar", color="skyblue")
plt.title("Total Profit by Industry")
plt.xlabel("Industry")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/profit_by_industry.png")
plt.show()

# Finding: Technology has the highest total profit, while Restaurants has the largest total loss.
# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Business Question: How does average loan amount differ by loan status?

# Analysis
average_loan_by_status = df.groupby("loan_status")["loan_amount"].mean().sort_values(
    ascending=False
)
print("\nAverage Loan Amount by Status:")
print(average_loan_by_status)

# Chart
plt.figure(figsize=(8, 5))
average_loan_by_status.plot(kind="bar", color="skyblue")
plt.title("Average Loan Amount by Loan Status")
plt.xlabel("Loan Status")
plt.ylabel("Average Loan Amount ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/average_loan_by_status.png")
plt.show()

# Finding: Current loans have the highest average loan amount, while Paid Off loans have the lowest.

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")