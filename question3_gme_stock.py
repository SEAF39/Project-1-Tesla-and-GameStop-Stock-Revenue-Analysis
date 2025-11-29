# question3_gme_stock.py

# Import libraries
import yfinance as yf
import pandas as pd

# Download GameStop stock data
gme_data = yf.download("GME", start="2002-01-01", end="2025-11-29")

# Reset index so 'Date' becomes a column
gme_data.reset_index(inplace=True)

# Display first five rows
print("GME Stock Data (first 5 rows):")
print(gme_data.head())

# Save to CSV (optional)
gme_data.to_csv("gme_data.csv", index=False)
