# S&P 500 Stock Dashboard

A multi-page interactive dashboard built with Plotly Dash that explores S&P 500 stock performance using the **all_stocks_5yr.csv** dataset.  
The app lets you quickly visualize average prices, total trading volume, and year-on-year price changes for all tickers in the dataset.

---

## Features

- 📊 **Price & Volume page**
  - Select a **year** and see:
    - Top 30 tickers by **average closing price**
    - Top 30 tickers by **total trading volume**
  - KPI cards showing:
    - Top gainer (YoY %)
    - Top loser (YoY %)
    - Highest average price

- 📈 **Price Change % page**
  - Visualizes the **top 30 tickers by absolute year-on-year % price change**
  - Helps identify the most volatile names in the selected year

- 🎨 **Modern UI**
  - Dark themed layout using Dash + Bootstrap
  - Card-based design and responsive layout

---

## Tech Stack

- **Python**
- **Dash** (Plotly Dash)
- **Plotly Express**
- **pandas**
- **Dash Bootstrap Components**

---

## Data

This project uses the Kaggle-style dataset:

- `all_stocks_5yr.csv` – daily OHLCV data for S&P 500 tickers over ~5 years

The data is pre-processed into yearly summary CSV files inside a `processed_data/` folder, for example:

- `avg_price_<year>.csv` – average close price per ticker
- `volume_<year>.csv` – total traded volume per ticker
- `delta_<year>.csv` – year-on-year % price change per ticker

(You can regenerate these with the included data processing notebook/script.)

---

## Project Structure

```text
.
├── app.py                 # Dash app entry point (multi-page setup)
├── home.py                # "Price & Volume" page
├── delta.py               # "Price Change %" page
├── helpers.py             # Figure builders + KPI helpers
├── config.py              # Config values (years, colors, chart sizing)
├── processed_data/        # Precomputed yearly CSVs
└── assets/
    └── style.css          # Custom CSS for styling
