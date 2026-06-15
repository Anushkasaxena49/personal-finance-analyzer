import pandas as pd

df = pd.read_csv("data.csv")

income = df[df["Type"] == "Income"]["Amount"].sum()

expense = df[df["Type"] == "Expense"]["Amount"].sum()

balance = income - expense

print("Total Income:", income)
print("Total Expense:", expense)
print("Balance:", balance)

category_expense = df[df["Type"] == "Expense"].groupby("Category")["Amount"].sum()

print("\nCategory-wise Expenses:")
print(category_expense)

highest_category = category_expense.idxmax()

print("\nHighest Spending Category:", highest_category)

import matplotlib.pyplot as plt

category_expense.plot(kind="bar")

plt.title("Category Wise Expenses")
plt.xlabel("Category")
plt.ylabel("Amount")

plt.show()