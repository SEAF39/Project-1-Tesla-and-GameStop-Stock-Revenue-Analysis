import matplotlib.pyplot as plt
def make_graph(data, title):
    plt.figure(figsize=(10,5))
    plt.plot(data["Date"], data["Close"])
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Close Price (USD)")
    plt.show()