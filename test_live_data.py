from data_loader import load_market_data

data = load_market_data("NIFTY 50", source="CSV")

print("CSV data loaded successfully!")
print(data.tail())
print("Rows:", len(data))