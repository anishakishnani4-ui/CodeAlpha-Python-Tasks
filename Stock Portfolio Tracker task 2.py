# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300,
    "AMZN": 200
}
print("====== STOCK PORTFOLIO TRACKER ======")
num_stocks = int(input("Enter the number of different stocks: "))
total_investment = 0
portfolio = []
for i in range(num_stocks):
    print(f"\nStock {i + 1}")
    stock_name = input("Enter stock name (AAPL, TSLA, GOOG, MSFT, AMZN): ").upper()
    quantity = int(input("Enter quantity: "))
    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment
        portfolio.append([stock_name, quantity, price, investment])
        print(f"Price per share: ${price}")
        print(f"Investment in {stock_name}: ${investment}")
    else:
        print("Stock not found! Please enter a valid stock name.")
print("\n========== PORTFOLIO SUMMARY ==========")
for item in portfolio:
    print(f"Stock: {item[0]}")
    print(f"Quantity: {item[1]}")
    print(f"Price: ${item[2]}")
    print(f"Investment: ${item[3]}")
    print("---------------------------")
print(f"Total Investment Value = ${total_investment}")
with open("portfolio_summary.txt", "w") as file:
    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=========================\n")2
    for item in portfolio:
        file.write(f"Stock: {item[0]}\n")
        file.write(f"Quantity: {item[1]}\n")
        file.write(f"Price: ${item[2]}\n")
        file.write(f"Investment: ${item[3]}\n")
        file.write("-------------------------\n")
    file.write(f"\nTotal Investment Value = ${total_investment}")
print("\nPortfolio summary has been saved to 'portfolio_summary.txt'.")