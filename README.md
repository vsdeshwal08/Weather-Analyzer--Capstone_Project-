# Capstone Project - Weather Analyser

An exploratory data analysis (EDA) and visualization project built in Python (`pandas` & `matplotlib`) that analyzes **398 days** of daily meteorological records for **Delhi, India** (`weather.csv`, **January 1, 2013 – February 2, 2014**).

> **Submitted By:** Visvender Singh Deshwal (SOET, K. R. Mangalam University)  
> **Submitted To:** Ms. Pinky Kumari, Assistant Professor (SOET, K. R. Mangalam University)

---

## Project Structure

```text
.
├── WeatherAnalyser.py        # Main EDA & visualization script
├── weather.csv               # 398 daily weather records (Delhi, Jan 2013 – Feb 2014)
├── weather_dashboard.png     # 2x2 overview dashboard (temp, humidity, histogram, scatter)
├── monthly_and_wind.png      # Monthly average temperature & wind speed distribution
├── pressure_and_seasons.png  # Atmospheric pressure trend & seasonal temp vs. humidity
├── requirements.txt          # Python dependencies
├── .gitignore                # Excludes .venv, __pycache__, and IDE files
└── README.md                 # Project documentation
```

---

## Dataset Overview (`weather.csv`)

Contains **398 daily records** across **5 columns**:

| Column | Description | Unit |
| :--- | :--- | :--- |
| `date` | Observation date (`DD-MM-YYYY`) | Date |
| `temperature` | Daily average ambient temperature | °C |
| `humidity` | Daily relative humidity | % |
| `wind_speed` | Daily average wind speed | km/h |
| `meanpressure` | Mean sea-level atmospheric pressure | hPa |

---

## Key Findings & Weather Highlights

- **Temperature Range:** `6.00 °C` (05 Jan 2013) to `38.71 °C` (25 May 2013), with a mean of `23.86 °C`.
- **Heatwave Days (`> 35 °C`):** `17 days`.
- **Humidity Range:** `15.86 %` (01 May 2013) to `96.86 %` (21 Jan 2014), with a mean of `64.80 %`.
- **Wind Speed:** Mean `6.71 km/h`, peak gust `42.22 km/h` (09 Sep 2013), and `11` calm days (`0 km/h`).
- **Atmospheric Pressure:** `993.25 hPa` (04 Aug 2013) to `1023.00 hPa` (19 Jan 2014).
- **Temperature vs. Humidity Correlation:** Pearson `r = -0.56` (moderate inverse relationship).

### Seasonal Averages (Indian Meteorological Seasons)

| Season | Avg Temp (°C) | Avg Humidity (%) | Avg Wind (km/h) | Avg Pressure (hPa) |
| :--- | :---: | :---: | :---: | :---: |
| **Winter (Dec–Feb)** | 14.33 | 77.31 | 5.61 | 1017.26 |
| **Summer (Mar–May)** | 28.49 | 40.38 | 8.59 | 1005.98 |
| **Monsoon (Jun–Sep)** | 30.62 | 68.85 | 7.97 | 999.78 |
| **Post-Monsoon (Oct–Nov)** | 22.53 | 68.28 | 3.53 | 1012.56 |

---

## Visual Insights

### 1. Weather Overview Dashboard (`weather_dashboard.png`)
![Weather Overview Dashboard](weather_dashboard.png)

### 2. Monthly Temperature & Wind Speed (`monthly_and_wind.png`)
![Monthly Temperature and Wind Speed](monthly_and_wind.png)

### 3. Atmospheric Pressure & Seasonal Breakdown (`pressure_and_seasons.png`)
![Atmospheric Pressure and Seasons](pressure_and_seasons.png)

---

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/vsdeshwal08/Weather-Analyzer--Capstone_Project-.git
   cd Weather-Analyzer--Capstone_Project-
   ```
2. **Create a virtual environment & install dependencies:**
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
3. **Run the analyser:**
   ```bash
   python WeatherAnalyser.py
   ```
