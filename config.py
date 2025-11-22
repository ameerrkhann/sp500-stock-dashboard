# config.py

years = [2013, 2014, 2015, 2016, 2017, 2018]

import pandas as pd
sample_df = pd.read_csv("processed_data/avg_price_2017.csv")
tickers = sorted(sample_df['Name'].unique().tolist())   # ← already sorted now

# Chart settings (same as tutorial)
chart_height = 600
bar_colors = {
    "avg_close": "#00CC96",
    "total_volume": "#636EFA",
    "price_delta": "#EF553B"
}