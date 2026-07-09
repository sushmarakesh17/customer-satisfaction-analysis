# 1. Import Libraries

import pandas as pd
import matplotlib.pyplot as plt
import os

# 2. Create Output Folder

os.makedirs("outputs", exist_ok=True)

# 3. Load Dataset

df = pd.read_csv("customer_satisfaction.csv")

# 4. Display Dataset

print("\nCustomer Satisfaction Dataset")
print(df.head())

# 5. Dataset Information

print("\nDataset Information")
df.info()

# 6. Check Missing Values

print("\nMissing Values")
print(df.isnull().sum())

# 7. Average CSAT & NSAT

print("\nAverage CSAT:", round(df["CSAT"].mean(), 2))
print("Average NSAT:", round(df["NSAT"].mean(), 2))

# 8. Complaint Analysis

complaints = df["Complaint_Type"].value_counts()

print("\nComplaint Counts")
print(complaints)

plt.figure(figsize=(6,4))
complaints.plot(kind="bar")
plt.title("Complaint Types")
plt.xlabel("Complaint Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("outputs/complaint_chart.png")
plt.show()

# 9. Escalation Analysis

escalation = df["Escalated"].value_counts()

print("\nEscalation Summary")
print(escalation)

plt.figure(figsize=(5,5))
escalation.plot(kind="pie", autopct="%1.1f%%")
plt.title("Escalated Cases")
plt.ylabel("")
plt.tight_layout()
plt.savefig("outputs/escalation_chart.png")
plt.show()

# 10. Customer Satisfaction Distribution

plt.figure(figsize=(6,4))
df["CSAT"].value_counts().sort_index().plot(kind="bar")
plt.title("Customer Satisfaction Scores")
plt.xlabel("CSAT Score")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("outputs/satisfaction_chart.png")
plt.show()

# 11. Average Resolution Time

print("\nAverage Resolution Days:",
      round(df["Resolution_Days"].mean(), 2))

# 12. Business Insights

print("\n----- BUSINESS INSIGHTS -----")

print("Most Common Complaint:",
      df["Complaint_Type"].mode()[0])

print("Escalation Percentage:",
      round((df["Escalated"] == "Yes").mean() * 100, 2), "%")

print("Average CSAT:",
      round(df["CSAT"].mean(), 2))

print("Average NSAT:",
      round(df["NSAT"].mean(), 2))

# 13. Completion Message

print("\nProject Completed Successfully.")