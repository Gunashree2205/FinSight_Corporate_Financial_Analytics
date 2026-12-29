print("Welcome to FinSight AI")
print("Corporate Financial Intelligence Platform")

import pandas as pd

# Load Financial dataset
df = pd.read_csv("data/financial_data.csv")


# 1. Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# 2. Display last 5 rows
print("\nLast 5 Rows:")
print(df.tail())

# 3. Check number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# 4. Check column names
print("\nColumn Names:")
print(df.columns)

# 5. Check data types and missing values
print("\nDataset Information:")
print(df.info())

# 6. Statistical summary
print("\nStatistical Summary:")
print(df.describe())


# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check unique departments
print("\nDepartments:")
print(df["Department"].unique())


# =====================================
# FINANCIAL KPI CALCULATIONS
# =====================================

# 1. Calculate Gross Profit
df["Gross_Profit"] = df["Revenue"] - df["Cost_of_Goods_Sold"]

# 2. Calculate Operating Profit
df["Operating_Profit"] = df["Gross_Profit"] - df["Operating_Expenses"]

# 3. Calculate Gross Profit Margin
df["Gross_Profit_Margin"] = (df["Gross_Profit"] / df["Revenue"]) * 100

# 4. Calculate Operating Profit Margin
df["Operating_Profit_Margin"] = (df["Operating_Profit"] / df["Revenue"]) * 100


# Display calculated KPIs
print("\nFinancial KPI Analysis:")

print(
    df[
        [
            "Month",
            "Year",
            "Revenue",
            "Gross_Profit",
            "Operating_Profit",
            "Gross_Profit_Margin",
            "Operating_Profit_Margin",
        ]
    ]
)

# =====================================
# DEPARTMENT-WISE PROFITABILITY
# =====================================

department_analysis = df.groupby("Department").agg(
    {
        "Revenue": "sum",
        "Gross_Profit": "sum",
        "Operating_Profit": "sum",
        "Operating_Expenses": "sum",
    }
)

print("\nDepartment-wise Financial Analysis:")
print(department_analysis)


# Calculate department-wise profit margins

department_analysis["Gross_Profit_Margin"] = (
    department_analysis["Gross_Profit"] / department_analysis["Revenue"]
) * 100

department_analysis["Operating_Profit_Margin"] = (
    department_analysis["Operating_Profit"] / department_analysis["Revenue"]
) * 100

# Sort departments by operating profit margin
department_analysis = department_analysis.sort_values(
    by="Operating_Profit_Margin", ascending=False
)

print("\nDepartment-wise Profitability:")
print(department_analysis.round(2))


# =====================================
# DEPARTMENT-WISE PROFIT CHART
# =====================================

import matplotlib.pyplot as plt

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(department_analysis.index, department_analysis["Operating_Profit"])

# Add chart title and labels
plt.title("Department-wise Operating Profit")
plt.xlabel("Department")
plt.ylabel("Operating Profit (₹)")

# Display values above bars
for i, value in enumerate(department_analysis["Operating_Profit"]):
    plt.text(i, value, f"₹{value:,.0f}", ha="center", va="bottom")

plt.tight_layout()

# Save chart
plt.savefig("outputs/department_profit.png")

# Display chart
plt.show()

# =====================================
# BUDGET VS ACTUAL ANALYSIS
# =====================================

# Group data department-wise
budget_analysis = df.groupby("Department").agg({"Budget": "sum", "Actual_Spend": "sum"})

# Calculate variance
budget_analysis["Variance"] = (
    budget_analysis["Actual_Spend"] - budget_analysis["Budget"]
)

# Calculate variance percentage
budget_analysis["Variance_Percentage"] = (
    budget_analysis["Variance"] / budget_analysis["Budget"]
) * 100

# Identify overspending and underspending
budget_analysis["Status"] = budget_analysis["Variance"].apply(
    lambda x: "Overspending" if x > 0 else ("Underspending" if x < 0 else "On Budget")
)

print("\nBudget vs Actual Analysis:")
print(budget_analysis.round(2))


# =====================================
# BUDGET VS ACTUAL CHART
# =====================================

import numpy as np

departments = budget_analysis.index

budget = budget_analysis["Budget"]
actual = budget_analysis["Actual_Spend"]

x = np.arange(len(departments))
width = 0.35

plt.figure(figsize=(10, 6))

# Create two sets of bars
plt.bar(x - width / 2, budget, width, label="Budget")
plt.bar(x + width / 2, actual, width, label="Actual Spend")

# Add chart details
plt.title("Department-wise Budget vs Actual Spending")
plt.xlabel("Department")
plt.ylabel("Amount (₹)")
plt.xticks(x, departments)
plt.legend()

plt.tight_layout()

# Save and display
plt.savefig("outputs/budget_vs_actual.png")
plt.show()

# =====================================
# CASH FLOW ANALYSIS
# =====================================

# Calculate Net Cash Flow
df["Net_Cash_Flow"] = df["Cash_Inflow"] - df["Cash_Outflow"]

# Calculate Cash Flow Margin
df["Cash_Flow_Margin"] = (df["Net_Cash_Flow"] / df["Revenue"]) * 100

# Display monthly cash flow
print("\nMonthly Cash Flow Analysis:")

print(
    df[
        [
            "Month",
            "Year",
            "Cash_Inflow",
            "Cash_Outflow",
            "Net_Cash_Flow",
            "Cash_Flow_Margin",
        ]
    ].round(2)
)


# =====================================
# WORKING CAPITAL ANALYSIS
# =====================================

# Calculate Working Capital
df["Working_Capital"] = df["Accounts_Receivable"] - df["Accounts_Payable"]

# Calculate Receivables to Payables Ratio
df["AR_AP_Ratio"] = df["Accounts_Receivable"] / df["Accounts_Payable"]

# Display results
print("\nWorking Capital Analysis:")

print(
    df[
        [
            "Month",
            "Year",
            "Accounts_Receivable",
            "Accounts_Payable",
            "Working_Capital",
            "AR_AP_Ratio",
        ]
    ].round(2)
)

# =====================================
# WORKING CAPITAL TREND CHART
# =====================================

df["Period"] = df["Month"] + " " + df["Year"].astype(str)

plt.figure(figsize=(12, 6))

plt.plot(df["Period"], df["Working_Capital"], marker="o")

plt.title("Monthly Working Capital Trend")
plt.xlabel("Month")
plt.ylabel("Working Capital (₹)")
plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("outputs/working_capital_trend.png")

plt.show()

# =====================================
# ANNUAL FINANCIAL PERFORMANCE ANALYSIS
# =====================================

yearly_analysis = df.groupby("Year").agg(
    {
        "Revenue": "sum",
        "Gross_Profit": "sum",
        "Operating_Profit": "sum",
        "Operating_Expenses": "sum",
        "Cash_Inflow": "sum",
        "Cash_Outflow": "sum",
    }
)

# Calculate annual profit margins
yearly_analysis["Gross_Profit_Margin"] = (
    yearly_analysis["Gross_Profit"] / yearly_analysis["Revenue"]
) * 100

yearly_analysis["Operating_Profit_Margin"] = (
    yearly_analysis["Operating_Profit"] / yearly_analysis["Revenue"]
) * 100

print("\nAnnual Financial Performance:")
print(yearly_analysis.round(2))

# =====================================
# YEAR-OVER-YEAR GROWTH ANALYSIS
# =====================================

yearly_analysis["Revenue_Growth_%"] = yearly_analysis["Revenue"].pct_change() * 100

yearly_analysis["Operating_Profit_Growth_%"] = (
    yearly_analysis["Operating_Profit"].pct_change() * 100
)

yearly_analysis["Cash_Inflow_Growth_%"] = (
    yearly_analysis["Cash_Inflow"].pct_change() * 100
)

print("\nYear-over-Year Growth Analysis:")

print(
    yearly_analysis[
        [
            "Revenue",
            "Operating_Profit",
            "Revenue_Growth_%",
            "Operating_Profit_Growth_%",
            "Cash_Inflow_Growth_%",
        ]
    ].round(2)
)

# =====================================
# EXPENSE AND COST ANALYSIS
# =====================================

expense_analysis = df.groupby("Department").agg(
    {"Cost_of_Goods_Sold": "sum", "Operating_Expenses": "sum", "Revenue": "sum"}
)

# Calculate total expenses
expense_analysis["Total_Expenses"] = (
    expense_analysis["Cost_of_Goods_Sold"] + expense_analysis["Operating_Expenses"]
)

# Calculate expense percentage of revenue
expense_analysis["Expense_Ratio_%"] = (
    expense_analysis["Total_Expenses"] / expense_analysis["Revenue"]
) * 100


# Sort departments by total expenses
expense_analysis = expense_analysis.sort_values(by="Total_Expenses", ascending=False)

print("\nExpense and Cost Analysis:")
print(expense_analysis.round(2))

# =====================================
# REVENUE AND PROFITABILITY TREND
# =====================================

monthly_trend = df.groupby("Year").agg(
    {"Revenue": "sum", "Gross_Profit": "sum", "Operating_Profit": "sum"}
)

print("\nRevenue and Profitability Trend:")
print(monthly_trend.round(2))

# Revenue and Profitability Chart

plt.figure(figsize=(10, 6))

plt.plot(monthly_trend.index, monthly_trend["Revenue"], marker="o", label="Revenue")

plt.plot(
    monthly_trend.index,
    monthly_trend["Operating_Profit"],
    marker="o",
    label="Operating Profit",
)

plt.title("Annual Revenue vs Operating Profit")
plt.xlabel("Year")
plt.ylabel("Amount (₹)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("outputs/annual_revenue_profit_trend.png")
plt.show()

# =====================================
# EXPORT FINAL DATASET FOR TABLEAU
# =====================================

df.to_csv("outputs/finsight_tableau_data.csv", index=False)

print("\nFinal dataset exported successfully!")
print("File: outputs/finsight_tableau_data.csv")
