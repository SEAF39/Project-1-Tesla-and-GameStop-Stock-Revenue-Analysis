# question4_gme_revenue.py

# Import libraries
import pandas as pd
import requests
from bs4 import BeautifulSoup

# URL for GameStop revenue data
url = "https://www.macrotrends.net/stocks/charts/GME/gamestop/revenue"

# Fetch HTML content
html_data = requests.get(url).text
soup = BeautifulSoup(html_data, "html.parser")

# Create DataFrame to store revenue
gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])

# Locate the quarterly revenue table
for table in soup.find_all("table"):
    if "GameStop Quarterly Revenue" in str(table):
        rows = table.find_all("tr")
        for row in rows[1:]:
            cols = row.find_all("td")
            if len(cols) == 2:
                date = cols[0].text.strip()
                revenue = cols[1].text.strip().replace("$", "").replace(",", "")
                if revenue != "":
                    gme_revenue = gme_revenue.append({"Date": date, "Revenue": revenue}, ignore_index=True)

# Display last five rows
print("GME Revenue Data (last 5 rows):")
print(gme_revenue.tail())

# Optional: save to CSV
gme_revenue.to_csv("gme_revenue.csv", index=False)
