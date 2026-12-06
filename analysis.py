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
# Monthly Pollution Analysis

print("\n--- MONTHLY POLLUTION ANALYSIS ---")

# Convert Date column into datetime format
data["Date"] = pd.to_datetime(data["Date"])

# Extract month and year
data["Month"] = data["Date"].dt.to_period("M").astype(str)

# Calculate monthly average pollution
monthly_average = data.groupby("Month")[
    ["PM2.5", "PM10", "NO2", "SO2", "CO"]
].mean()

print("\nMonthly Average Pollution:")
print(monthly_average)

# Create monthly PM2.5 chart
monthly_average["PM2.5"].plot(
    kind="bar",
    title="Monthly Average PM2.5 Pollution"
)

plt.xlabel("Month")
plt.ylabel("Average PM2.5")
plt.tight_layout()
plt.savefig("monthly_pollution_chart.png")
plt.show()

print("\nMonthly Analysis completed!")
# City-wise PM10 comparison chart

print("\n--- CITY-WISE PM10 ANALYSIS ---")

average["PM10"].plot(kind="bar", color="orange")

plt.title("PM10 Pollution by City")
plt.xlabel("City")
plt.ylabel("Average PM10")
plt.tight_layout()
plt.savefig("pm10_city_comparison.png")
plt.show()

print("\nPM10 City Comparison completed!")