import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("stock_data.csv")

data = data[data["Close"] != "AAPL"]

data["Close"] = pd.to_numeric(data["Close"], errors="coerce")

data = data.dropna(subset=["Close"])

print(data.head())
print(data.describe())

data["SMA_10"] = data["Close"].rolling(window=10).mean()

plt.plot(data["Close"], label="Close Price")
plt.plot(data["SMA_10"], label="10-Day Moving Average")
plt.legend()
plt.title("Stock Price Analysis")
plt.show()
