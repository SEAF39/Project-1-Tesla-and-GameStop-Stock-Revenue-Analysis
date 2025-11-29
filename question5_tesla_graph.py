# question5_tesla_graph.py

import matplotlib.pyplot as plt

# Define the make_graph function
def make_graph(stock_data, revenue_data, title):
    fig, ax = plt.subplots(2, 1, figsize=(12,8))
    
    # Plot stock price
    ax[0].plot(stock_data['Date'], stock_data['Close'], color='blue')
    ax[0].set_title(f"{title} Stock Price")
    ax[0].set_ylabel("Stock Price ($)")
    
    # Plot revenue
    ax[1].bar(revenue_data['Date'], revenue_data['Revenue'], color='orange')
    ax[1].set_title(f"{title} Revenue")
    ax[1].set_ylabel("Revenue ($Millions)")
    
    # Rotate x-axis labels for readability
    ax[1].set_xticks(range(0, len(revenue_data['Date']), max(1, len(revenue_data)//10)))
    ax[1].set_xticklabels(revenue_data['Date'][::max(1, len(revenue_data)//10)], rotation=45)
    
    plt.tight_layout()
    plt.show()

# Example usage for Tesla
make_graph(tesla_data, tesla_revenue, "Tesla")
