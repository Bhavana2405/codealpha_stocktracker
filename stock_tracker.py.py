# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}

total_investment = 0
portfolio = {}

n = int(input("Enter the number of stocks: "))

for i in range(n):
    stock = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock in stock_prices:
        investment = stock_prices[stock] * quantity
        portfolio[stock] = quantity
        total_investment += investment
    else:
        print("Stock not found!")

print("\nPortfolio Details:")
for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(f"{stock} - Quantity: {quantity}, Value: ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

# Save result to a text file
with open("portfolio.txt", "w") as file:
    file.write("Portfolio Details\n")
    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock} - Quantity: {quantity}, Value: ${value}\n")

    file.write(f"\nTotal Investment Value: ${total_investment}")

print("Portfolio saved to portfolio.txt")