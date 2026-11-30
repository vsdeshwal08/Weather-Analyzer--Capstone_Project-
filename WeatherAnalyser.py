from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Auto-locate weather.csv in this folder or any subfolder
BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "weather.csv"
if not csv_path.exists():
    matches = list(BASE_DIR.rglob("*weather*.csv"))
    if not matches:
        raise FileNotFoundError(f"Could not find weather.csv anywhere inside {BASE_DIR}. Please copy weather.csv into {BASE_DIR}.")
    csv_path = matches[0]

df = pd.read_csv(csv_path)

print("\n--- Dataset Preview (First 5 Rows) ---")
print(df.head())

print("\n--- Dataset Summary ---")
print(df.describe().round(2))

# 2. Clean & prepare data
df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
df = df.dropna(subset=["date"]).sort_values(by="date").reset_index(drop=True)

# 3. Feature Engineering: Seasons & Rolling Averages
def get_season(month):
    if month in [12, 1, 2]:
        return "Winter (Dec-Feb)"
    elif month in [3, 4, 5]:
        return "Summer (Mar-May)"
    elif month in [6, 7, 8, 9]:
        return "Monsoon (Jun-Sep)"
    else:
        return "Post-Monsoon (Oct-Nov)"

df["season"] = df["date"].dt.month.apply(get_season)
df["month"] = df["date"].dt.to_period("M")
df["temp_7d_avg"] = df["temperature"].rolling(window=7).mean()
df["pressure_7d_avg"] = df["meanpressure"].rolling(window=7).mean()

# 4. Key Weather Highlights & Extremes (including Pressure & Outliers)
hottest = df.loc[df["temperature"].idxmax()]
coldest = df.loc[df["temperature"].idxmin()]
most_humid = df.loc[df["humidity"].idxmax()]
least_humid = df.loc[df["humidity"].idxmin()]
windiest = df.loc[df["wind_speed"].idxmax()]
highest_press = df.loc[df["meanpressure"].idxmax()]
lowest_press = df.loc[df["meanpressure"].idxmin()]

print("\n--- Key Weather Highlights (Delhi, Jan 2013 - Feb 2014) ---")
print(f"Hottest day          : {hottest['date'].strftime('%d-%m-%Y')} ({hottest['temperature']:.2f} °C)")
print(f"Coldest day          : {coldest['date'].strftime('%d-%m-%Y')} ({coldest['temperature']:.2f} °C)")
print(f"Most humid day       : {most_humid['date'].strftime('%d-%m-%Y')} ({most_humid['humidity']:.2f} %)")
print(f"Least humid day      : {least_humid['date'].strftime('%d-%m-%Y')} ({least_humid['humidity']:.2f} %)")
print(f"Windiest day         : {windiest['date'].strftime('%d-%m-%Y')} ({windiest['wind_speed']:.2f} km/h)")
print(f"Highest pressure     : {highest_press['date'].strftime('%d-%m-%Y')} ({highest_press['meanpressure']:.2f} hPa)")
print(f"Lowest pressure      : {lowest_press['date'].strftime('%d-%m-%Y')} ({lowest_press['meanpressure']:.2f} hPa)")
print(f"Heatwave days (>35°C): {(df['temperature'] > 35).sum()} days")
print(f"Calm days (0 km/h)   : {(df['wind_speed'] == 0).sum()} days")

# 5. Monthly, Seasonal & Year-over-Year Summaries
monthly_avg = df.groupby("month")[["temperature", "humidity", "wind_speed", "meanpressure"]].mean().round(2)
print("\n--- Monthly Averages ---")
print(monthly_avg)

season_order = ["Winter (Dec-Feb)", "Summer (Mar-May)", "Monsoon (Jun-Sep)", "Post-Monsoon (Oct-Nov)"]
seasonal_avg = (
    df.groupby("season")[["temperature", "humidity", "wind_speed", "meanpressure"]]
    .mean()
    .reindex(season_order)
    .round(2)
)
print("\n--- Seasonal Averages ---")
print(seasonal_avg)

jan_comparison = monthly_avg.loc[["2013-01", "2014-01"]]
print("\n--- Year-over-Year Comparison (Jan 2013 vs. Jan 2014) ---")
print(jan_comparison)

# Correlation between temperature and humidity
corr_temp_hum = df["temperature"].corr(df["humidity"])
print(f"\nTemperature vs Humidity correlation: {corr_temp_hum:.2f}")

# 6. Visualization 1: 2x2 Weather Overview Dashboard
fig1, axes = plt.subplots(2, 2, figsize=(14, 9.5))
fig1.suptitle("Delhi Weather Data Overview (Jan 2013 - Feb 2014)", fontsize=15, fontweight="bold")

# (a) Temperature Trend + Extremes
axes[0, 0].plot(df["date"], df["temperature"], color="royalblue", alpha=0.45, label="Daily Temp")
axes[0, 0].plot(df["date"], df["temp_7d_avg"], color="darkblue", linewidth=2, label="7-Day Avg")
axes[0, 0].scatter([hottest["date"], coldest["date"]], [hottest["temperature"], coldest["temperature"]],
                   color=["crimson", "navy"], zorder=5)
axes[0, 0].annotate(f"Peak: {hottest['temperature']:.1f}°C\n({hottest['date'].strftime('%d %b %Y')})",
                    xy=(hottest["date"], hottest["temperature"]), xytext=(15, -18),
                    textcoords="offset points", fontsize=8.5, fontweight="bold", color="crimson",
                    arrowprops=dict(arrowstyle="->", color="crimson", lw=1))
axes[0, 0].annotate(f"Low: {coldest['temperature']:.1f}°C\n({coldest['date'].strftime('%d %b %Y')})",
                    xy=(coldest["date"], coldest["temperature"]), xytext=(15, 5),
                    textcoords="offset points", fontsize=8.5, fontweight="bold", color="navy",
                    arrowprops=dict(arrowstyle="->", color="navy", lw=1))
axes[0, 0].set_title("Temperature Trend Over Time")
axes[0, 0].set_xlabel("Date")
axes[0, 0].set_ylabel("Temperature (°C)")
axes[0, 0].tick_params(axis="x", rotation=30)
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# (b) Humidity Trend + Extremes
axes[0, 1].plot(df["date"], df["humidity"], color="darkorange", linewidth=1.2)
axes[0, 1].scatter([most_humid["date"], least_humid["date"]], [most_humid["humidity"], least_humid["humidity"]],
                   color=["darkred", "teal"], zorder=5)
axes[0, 1].annotate(f"Max: {most_humid['humidity']:.1f}%\n({most_humid['date'].strftime('%d %b %Y')})",
                    xy=(most_humid["date"], most_humid["humidity"]), xytext=(-85, -12),
                    textcoords="offset points", fontsize=8.5, fontweight="bold", color="darkred",
                    arrowprops=dict(arrowstyle="->", color="darkred", lw=1))
axes[0, 1].annotate(f"Min: {least_humid['humidity']:.1f}%\n({least_humid['date'].strftime('%d %b %Y')})",
                    xy=(least_humid["date"], least_humid["humidity"]), xytext=(15, 2),
                    textcoords="offset points", fontsize=8.5, fontweight="bold", color="teal",
                    arrowprops=dict(arrowstyle="->", color="teal", lw=1))
axes[0, 1].set_title("Humidity Trend Over Time")
axes[0, 1].set_xlabel("Date")
axes[0, 1].set_ylabel("Humidity (%)")
axes[0, 1].tick_params(axis="x", rotation=30)
axes[0, 1].grid(True, alpha=0.3)

# (c) Temperature Histogram
axes[1, 0].hist(df["temperature"], bins=20, color="skyblue", edgecolor="black")
axes[1, 0].axvline(df["temperature"].mean(), color="red", linestyle="--", linewidth=1.5,
                   label=f"Mean: {df['temperature'].mean():.1f} °C")
axes[1, 0].set_title("Temperature Distribution (Histogram)")
axes[1, 0].set_xlabel("Temperature (°C)")
axes[1, 0].set_ylabel("Number of Days")
axes[1, 0].legend()
axes[1, 0].grid(True, alpha=0.3)

# (d) Temperature vs Humidity Scatter Plot
axes[1, 1].scatter(df["temperature"], df["humidity"], color="teal", alpha=0.6, edgecolors="white")
axes[1, 1].set_title(f"Temperature vs Humidity (r = {corr_temp_hum:.2f})")
axes[1, 1].set_xlabel("Temperature (°C)")
axes[1, 1].set_ylabel("Humidity (%)")
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
fig1.savefig(BASE_DIR / "weather_dashboard.png", dpi=150)

# 7. Visualization 2: Monthly Average Temperature & Wind Speed Histogram
fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
fig2.suptitle("Monthly Temperature & Wind Speed Insights (Delhi, 2013 - 2014)", fontsize=15, fontweight="bold")

month_labels = monthly_avg.index.astype(str)
ax1.bar(month_labels, monthly_avg["temperature"], color="coral", edgecolor="black")
ax1.set_title("Average Temperature by Month")
ax1.set_xlabel("Month")
ax1.set_ylabel("Avg Temperature (°C)")
ax1.tick_params(axis="x", rotation=45)
ax1.grid(True, axis="y", alpha=0.3)

ax2.hist(df["wind_speed"], bins=20, color="lightgreen", edgecolor="black")
ax2.axvline(df["wind_speed"].mean(), color="darkgreen", linestyle="--", linewidth=1.5,
            label=f"Mean: {df['wind_speed'].mean():.1f} km/h")
ax2.annotate(f"Max Gust: {windiest['wind_speed']:.1f} km/h\n({windiest['date'].strftime('%d %b %Y')})",
             xy=(windiest["wind_speed"], 1), xytext=(-115, 35),
             textcoords="offset points", fontsize=8.5, fontweight="bold", color="darkgreen",
             arrowprops=dict(arrowstyle="->", color="darkgreen", lw=1))
ax2.set_title("Wind Speed Distribution (Histogram)")
ax2.set_xlabel("Wind Speed (km/h)")
ax2.set_ylabel("Number of Days")
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
fig2.savefig(BASE_DIR / "monthly_and_wind.png", dpi=150)

# 8. Visualization 3: Atmospheric Pressure Trend & Dual-Axis Seasonal Comparison
fig3, (ax3, ax4) = plt.subplots(1, 2, figsize=(14, 5))
fig3.suptitle("Atmospheric Pressure & Seasonal Breakdown (Delhi, 2013 - 2014)", fontsize=15, fontweight="bold")

# (a) Pressure Trend + Extremes
ax3.plot(df["date"], df["meanpressure"], color="mediumpurple", alpha=0.45, label="Daily Pressure")
ax3.plot(df["date"], df["pressure_7d_avg"], color="indigo", linewidth=2, label="7-Day Avg")
ax3.scatter([highest_press["date"], lowest_press["date"]], [highest_press["meanpressure"], lowest_press["meanpressure"]],
            color=["indigo", "crimson"], zorder=5)
ax3.annotate(f"Max: {highest_press['meanpressure']:.1f} hPa\n({highest_press['date'].strftime('%d %b %Y')})",
             xy=(highest_press["date"], highest_press["meanpressure"]), xytext=(-95, -18),
             textcoords="offset points", fontsize=8.5, fontweight="bold", color="indigo",
             arrowprops=dict(arrowstyle="->", color="indigo", lw=1))
ax3.annotate(f"Min: {lowest_press['meanpressure']:.1f} hPa\n({lowest_press['date'].strftime('%d %b %Y')})",
             xy=(lowest_press["date"], lowest_press["meanpressure"]), xytext=(15, 2),
             textcoords="offset points", fontsize=8.5, fontweight="bold", color="crimson",
             arrowprops=dict(arrowstyle="->", color="crimson", lw=1))
ax3.set_title("Atmospheric Pressure Trend Over Time")
ax3.set_xlabel("Date")
ax3.set_ylabel("Mean Pressure (hPa)")
ax3.legend(loc="lower left")
ax3.grid(True, alpha=0.3)
ax3.tick_params(axis="x", rotation=30)

# (b) Dual-Axis Seasonal Average Temperature vs Humidity
x = list(range(len(season_order)))
width = 0.36
ax4_right = ax4.twinx()

bars1 = ax4.bar([i - width/2 for i in x], seasonal_avg["temperature"], width, label="Avg Temp (°C)", color="tomato", edgecolor="black")
bars2 = ax4_right.bar([i + width/2 for i in x], seasonal_avg["humidity"], width, label="Avg Humidity (%)", color="dodgerblue", edgecolor="black")

ax4.set_title("Seasonal Averages: Temperature vs. Humidity")
ax4.set_xticks(x)
ax4.set_xticklabels(["Winter\n(Dec-Feb)", "Summer\n(Mar-May)", "Monsoon\n(Jun-Sep)", "Post-Monsoon\n(Oct-Nov)"])
ax4.set_ylabel("Avg Temperature (°C)", color="tomato", fontweight="bold")
ax4_right.set_ylabel("Avg Humidity (%)", color="dodgerblue", fontweight="bold")
ax4.set_ylim(0, 42)
ax4_right.set_ylim(0, 95)
ax4.grid(True, axis="y", alpha=0.3)

handles1, labels1 = ax4.get_legend_handles_labels()
handles2, labels2 = ax4_right.get_legend_handles_labels()
ax4.legend(handles1 + handles2, labels1 + labels2, loc="upper right")

for bar in bars1:
    ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.6, f"{bar.get_height():.1f}°C", ha="center", va="bottom", fontsize=8.5)
for bar in bars2:
    ax4_right.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.2, f"{bar.get_height():.1f}%", ha="center", va="bottom", fontsize=8.5)

plt.tight_layout()
fig3.savefig(BASE_DIR / "pressure_and_seasons.png", dpi=150)

print("\nSaved charts: weather_dashboard.png, monthly_and_wind.png, and pressure_and_seasons.png")
plt.show()