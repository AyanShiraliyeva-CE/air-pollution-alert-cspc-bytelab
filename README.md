# 🌫️ Air Pollution Alert

**A Python-based air quality analysis and historical pollution risk assessment project.**

Air Pollution Alert analyzes historical air pollution data from 12 monitoring stations in Beijing, China. It identifies temporal patterns in PM2.5 concentrations and estimates the historical likelihood of daily pollution levels exceeding a predefined threshold.

The project combines data processing, statistical analysis, historical risk assessment, data visualization, automated testing, and workflow management.

> **Note:** This project uses historical data and statistical methods. It does not use Machine Learning or provide real-time air quality monitoring.

---

## 📑 Table of Contents

- [Project Objectives](#-project-objectives)
- [Dataset](#-dataset)
- [Methodology](#-methodology)
- [Risk Classification](#-risk-classification)
- [Visual Results](#-visual-results)
- [Evaluation](#-evaluation)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Installation](#-installation)
- [Running the Project](#-running-the-project)
- [Running Tests](#-running-tests)

---

## 🎯 Project Objectives

- Analyze historical PM2.5 concentration patterns.
- Compare daily pollution levels between weekdays and weekends.
- Investigate hourly and seasonal pollution variations.
- Identify station-specific periods with a higher probability of daily PM2.5 threshold exceedance.
- Construct historical pollution risk calendars.
- Compare different risk calendar configurations.
- Evaluate risk-based predictions against a simple baseline.
- Visualize pollution patterns across monitoring stations.

## 📊 Dataset

The project uses the **Beijing Multi-Site Air-Quality Dataset**, which contains hourly air pollution measurements from 12 monitoring stations.

| Dataset characteristic | Description |
|---|---|
| Location | Beijing, China |
| Period | March 2013 – February 2017 |
| Monitoring stations | 12 |
| Time resolution | Hourly |
| Main variable | PM2.5 |
| Additional variables | PM10, SO2, NO2, CO, O3 and meteorological measurements |

**Dataset source:** [Beijing Multi-Site Air-Quality Dataset – Kaggle](https://www.kaggle.com/datasets/sid321axn/beijing-multisite-airquality-data-set)

## ⚙️ Methodology

### 1. Data Collection and Cleaning

- Load data from all 12 monitoring stations.
- Combine individual station datasets.
- Convert date and time columns into datetime format.
- Remove duplicate station-hour observations.
- Replace negative pollutant measurements with missing values.
- Classify observations as weekdays or weekends.

### 2. Statistical Analysis

The project performs:

- Hourly PM2.5 concentration analysis.
- Weekday and weekend comparisons.
- Mann–Whitney U statistical test.
- Statistical effect size calculation.
- Normality assessment using the Shapiro–Wilk test.
- Q-Q plot of the original PM2.5 values (the Shapiro–Wilk test is applied to both the original and the log-transformed values).

### 3. Daily Data Preparation

Hourly measurements are converted into daily observations for historical risk assessment.

For each monitoring station and date:

- Calculate the daily mean PM2.5 concentration.
- Count the number of valid hourly measurements.
- Retain days with at least **18 valid hourly measurements**.

The 18-hour requirement is a project-defined data-quality criterion used to avoid calculating daily averages from days with too many missing observations.

### 4. Historical Risk Calendar

A historical risk calendar is constructed using training data.

The calendar estimates the proportion of days exceeding the selected PM2.5 threshold for different combinations of:

- Monitoring station
- Month
- Day type (weekday or weekend)

The predefined threshold is **75 µg/m³**, applied to the daily mean PM2.5 concentration.

This threshold is based on the WHO 2021 Air Quality Guidelines interim target IT-1 for 24-hour PM2.5 concentration.

### 5. Temporal Data Splitting

The project uses chronological data splitting to avoid using future observations when constructing historical risk calendars.

| Dataset | Period | Purpose |
|---|---|---|
| Training | Before 2015 | Construct historical risk calendars |
| Validation | 2015 | Compare calendar configurations |
| Final test | 2016 onwards | Evaluate the selected risk assessment approach |

For the final test, the calendars are rebuilt on the training and validation data together (2013–2015).
The final test period is kept separate from the training and validation periods.

## 🚦 Risk Classification

Historical exceedance proportions are used to classify pollution risk into three levels.

| Risk level | Historical exceedance share |
|---|---:|
| 🟢 Low | Below 0.35 |
| 🟡 Medium | 0.35 – below 0.50 |
| 🔴 High | 0.50 or higher |

The classification represents the historical frequency of similar days exceeding the threshold. It is not a measurement of current air quality.

## 📈 Visual Results

The project generates the following visualizations.

### Hourly PM2.5 Profile

Compares average hourly PM2.5 concentrations between weekdays and weekends.

![Hourly PM2.5 Profile](results/figures/hourly_profile.png)

### Q-Q Plot

Examines how the distribution of 
PM2.5 differs from a normal distribution.

![Q-Q Plot](results/figures/qq_plot.png)

### Historical Risk Heatmap

Shows the weighted historical share of days exceeding the daily PM2.5 threshold across different months and day types.

![Historical Risk Heatmap](results/figures/risk_heatmap.png)

### Monitoring Station Comparison

Compares the historical share of days exceeding the threshold across the 12 monitoring stations.

![Station Comparison](results/figures/station_comparison.png)

## 🧪 Evaluation

The project evaluates historical risk-based predictions using:

- Precision
- Recall
- F1-score
- Base rate
- Lift

Different risk calendar configurations are compared, including:

- Station and month
- Station, day type and month

The project also uses an **all-days-dangerous baseline**, which classifies every evaluated day as exceeding the threshold.

### Final Test Results

| Rule | Precision | Recall | F1-score | Lift |
|---|---:|---:|---:|---:|
| All days dangerous (baseline) | 0.366 | 1.000 | 0.536 | — |
| Station + month | 0.360 | 0.313 | 0.335 | 0.984 |
| Station + day type + month | 0.386 | 0.387 | 0.386 | 1.054 |

The station + day type + month configuration achieved a slightly higher precision and lift than the baseline. However, its F1-score was lower because it identified fewer actual exceedance days.

These results indicate that the historical calendar provides some useful risk differentiation, but its performance is limited and should not be interpreted as a reliable real-time prediction system.

## 📁 Project Structure

```text
Air-Pollution-Alert/
│
├── data/
│   └── raw/                         # Raw air quality datasets
│
├── results/
│   ├── figures/                     # Generated visualizations
│   └── tables/                      # Analysis and evaluation tables
│
├── src/
│   ├── alert.py                     # Interactive historical risk alert
│   ├── analysis.py                  # Statistical analysis
│   ├── data_utils.py                # Data loading and cleaning
│   ├── evaluate.py                  # Prediction evaluation
│   ├── make_figures.py              # Figures for the paper and README
│   ├── make_tables.py               # Analysis and evaluation tables
│   ├── risk.py                      # Daily risk calendar and classification
│   ├── settings.py                  # Project settings
│   └── visualize.py                 # Visualization functions
│
├── tests/                           # Automated tests
│
├── environment.yml                  # Python environment dependencies
├── Snakefile                        # Snakemake workflow
├── README.md
├── LICENSE
└── .gitignore
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| SciPy | Statistical analysis |
| Matplotlib | Data visualization |
| Pytest | Automated testing |
| Snakemake | Workflow automation |

## 💻 Installation

Create the Conda environment from the project root directory:

```bash
conda env create -f environment.yml
```

Activate the environment:

```bash
conda activate air-pollution-alert
```

Make sure all 12 station CSV files are available in:

```text
data/raw/
```

## ▶️ Running the Project

### Generate Analysis Tables and Figures

Run the complete Snakemake workflow:

```bash
snakemake --cores 1
```

Snakemake manages the workflow and generates or updates the required analysis tables and figures.

### Run the Interactive Risk Alert

```bash
python -m src.alert
```

The interactive program uses the historical risk calendar to assess the selected monitoring station, day type and month.

It returns the corresponding historical risk classification when a matching calendar entry is available.

## ✅ Running Tests

Run the automated test suite:

```bash
python -m pytest -v
```

The tests cover:

- Data loading and cleaning.
- Statistical analysis.
- Daily data preparation.
- Risk calendar construction.
- Risk classification.
- Prediction evaluation.
- Visualization output.
- Pipeline output definitions.

*Developed as the capstone project for the Computer Science for Physics and Chemistry (CSPC) course at UFAZ.*
---