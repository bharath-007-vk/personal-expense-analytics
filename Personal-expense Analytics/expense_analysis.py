import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("data/expenses.csv")

# Display first five records
print("FIRST FIVE RECORDS")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION")
df.info()

# Display statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Display dataset size
print("\nDATASET SIZE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
# Income and Expense Analysis

total_income = df[df["Type"] == "Income"]["Amount"].sum()

total_expenses = df[df["Type"] == "Expense"]["Amount"].sum()

savings = total_income - total_expenses

print("\nINCOME AND EXPENSE ANALYSIS")

print("Total Income:", total_income)

print("Total Expenses:", total_expenses)

print("Remaining Savings:", savings)


# Category-wise Expense Analysis

print("\nCATEGORY-WISE EXPENSES")

category_expenses = df[df["Type"] == "Expense"].groupby("Category")["Amount"].sum()

print(category_expenses)
# Category-wise Expense Visualization

plt.figure(figsize=(8, 5))

category_expenses.plot(kind="bar")

plt.title("Category-wise Expense Analysis")
plt.xlabel("Expense Category")
plt.ylabel("Total Amount (₹)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("category_expenses.png")

plt.show()