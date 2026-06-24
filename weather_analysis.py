import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def generate_sample_data():
    """Generates a 30-day mock weather dataset if the file doesn't exist."""
    np.random.seed(42)
    dates = pd.date_range(start="2026-06-01", periods=30)
    
    data = {
        "Date": dates,
        "Temperature_C": np.random.uniform(22, 38, size=30).round(1),
        "Humidity_Percent": np.random.uniform(40, 85, size=30).round(0),
        "Precipitation_mm": np.random.choice([0.0, 0.0, 2.5, 12.0, 0.0, 5.4, 18.2], size=30)
    }
    
    df = pd.DataFrame(data)
    df.to_csv("daily_weather_data.csv", index=False)
    print("[INFO] Generated a fresh dataset file: 'daily_weather_data.csv'\n")

def main():
    # Ensure dataset exists before starting analysis
    if not os.path.exists("daily_weather_data.csv"):
        generate_sample_data()

    print("==================================================")
    print("         WEATHER DATA ANALYSIS PIPELINE           ")
    print("==================================================")

    # 1. Load data into a Pandas DataFrame
    df = pd.read_csv("daily_weather_data.csv")
    df['Date'] = pd.to_datetime(df['Date'])

    # Display dataset preview
    print("📊 DATASET PREVIEW (FIRST 5 ROWS):")
    print(df.head(), "\n")

    # 2. Compute Core Statistical Calculations
    print("📈 CALCULATED SUMMARY METRICS:")
    print(df.describe(), "\n")

    avg_temp = df["Temperature_C"].mean()
    max_humidity = df["Humidity_Percent"].max()
    total_rain = df["Precipitation_mm"].sum()

    print(f"👉 Mean Temperature: {avg_temp:.2f}°C")
    print(f"👉 Peak Humidity Level: {max_humidity}%")
    print(f"👉 Cumulative Rainfall: {total_rain:.1f} mm")
    print("==================================================")

    # 3. Data Visualization
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(14, 6))

    # Subplot 1: Temperature Trend over Time
    plt.subplot(1, 2, 1)
    sns.lineplot(data=df, x="Date", y="Temperature_C", marker="o", color="crimson", linewidth=2)
    plt.title("Daily Temperature Trends", fontsize=14, fontweight='bold')
    plt.xlabel("Timeline Date")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=45)

    # Subplot 2: Rainfall Distribution per Day
    plt.subplot(1, 2, 2)
    sns.barplot(data=df, x=df["Date"].dt.strftime('%d'), y="Precipitation_mm", color="royalblue")
    plt.title("Daily Precipitation Volumes", fontsize=14, fontweight='bold')
    plt.xlabel("Day of Month")
    plt.ylabel("Rainfall (mm)")

    # Adjust positioning and render windows
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()