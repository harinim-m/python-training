import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")
df = df.dropna(subset=["salary", "department"])

# 1. Bar chart
avg = df.groupby("department")["salary"].mean()
bars = plt.bar(avg.index, avg.values)
plt.bar_label(bars, fmt="%.0f")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.savefig("bar.png")
plt.close()

# 2. Histogram
plt.hist(df["salary"], bins=5, edgecolor="black")
plt.title("Salary Histogram")
plt.xlabel("Salary")
plt.ylabel("Count")
plt.savefig("histogram.png")
plt.close()

# 3. Scatter plot
for dept, group in df.groupby("department"):
    plt.scatter(group["id"], group["salary"], label=dept)
plt.title("ID vs Salary")
plt.xlabel("ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("scatter.png")
plt.close()

# 4. Line chart
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("line.png")
plt.close()

print("All 4 charts saved")