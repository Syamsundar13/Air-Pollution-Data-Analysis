import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("pollution_data.csv")

# Display data
print("AIR POLLUTION DATA")
print(data)

# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Average pollution by city
average = data.groupby("City")[
    ["PM2.5", "PM10", "NO2", "SO2", "CO"]
].mean()

print("\nAverage Pollution by City:")
print(average)

# PM2.5 comparison chart
average["PM2.5"].plot(kind="bar")

plt.title("PM2.5 Pollution by City")
plt.xlabel("City")
plt.ylabel("Average PM2.5")
plt.tight_layout()
plt.savefig("pollution_chart.png")
plt.show()

# Correlation heatmap
sns.heatmap(
    data[["PM2.5", "PM10", "NO2", "SO2", "CO"]].corr(),
    annot=True
)

plt.title("Pollution Correlation")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()

print("\nAnalysis completed successfully!")
# Data Quality Report

print("\n--- DATA QUALITY REPORT ---")

print("Dataset Shape:", data.shape)

print("\nMissing Values:")
print(data.isnull().sum())

print("\nDuplicate Rows:", data.duplicated().sum())

print("\nStatistical Summary:")
print(data.describe())

print("\nData Quality Report completed!")