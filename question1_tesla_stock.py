# Import libraries
import yfinance as yf
import pandas as pd

# Download Tesla stock data
tesla_data = yf.download("TSLA", start="2010-01-01", end="2025-11-29")

# Reset index
tesla_data.reset_index(inplace=True)

# Display first five rows
print("Tesla Stock Data (first 5 rows):")
print(tesla_data.head())

# Save to CSV
tesla_data.to_csv("tesla_data.csv", index=False)
