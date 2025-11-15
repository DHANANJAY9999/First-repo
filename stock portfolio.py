import csv
import sys

# Key Concept: dictionary - Hardcoded stock prices as per Simplified Scope
PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "MSFT": 405.50,
    "GOOGL": 155.25,
    "AMZN": 185.75
}

def calculate_portfolio_value():
    """
    Handles user input for stocks and quantities, and calculates the total 
    investment value using basic arithmetic.
    """
    portfolio = {}
    total_value = 0.0
    
    print("\n--- Stock Portfolio Tracker ---")
    print("Available Stocks (Hardcoded Prices):", list(PRICES.keys()))

    while True:
        ticker = input("Enter Stock Ticker (e.g., AAPL) or type 'DONE': ").strip().upper()
        if ticker == 'DONE':
            break

        price = PRICES.get(ticker)
        if price is None:
            print(f" Price for '{ticker}' not found in the hardcoded list.")
            continue

        try:
            # Key Concept: input/output & Validation
            quantity = int(input(f"Enter quantity for '{ticker}': "))
            if quantity <= 0:
                 raise ValueError
        except ValueError:
            print(" Invalid input. Please enter a positive integer for quantity.")
            continue
        
        # Key Concept: basic arithmetic & dictionary update
        investment = quantity * price
        total_value += investment
        
        # Store holdings in the portfolio dictionary
        portfolio[ticker] = {"quantity": quantity, "price": price, "value": investment}
        print(f" {ticker} added. Current Total Investment: ${total_value:.2f}")

    return portfolio, total_value

def display_and_save(portfolio, total_value):
    """Displays the summary and handles the optional file saving."""
    print("\n\n---  Portfolio Summary ---")
    if not portfolio:
        print("Portfolio is empty. No investment calculated.")
        return
        
    print(f"**Total Investment Value: ${total_value:.2f}**")
    print("\nIndividual Holdings:")
    for ticker, data in portfolio.items():
        print(f"  **{ticker}**: {data['quantity']} shares @ ${data['price']:.2f} | Value: ${data['value']:.2f}")
    
    # Optional file handling (.csv file)
    if input("\nSave summary to 'portfolio_summary.csv'? (y/n): ").lower() == 'y':
        # Key Concept: file handling (optional)
        filename = 'portfolio_summary.csv'
        try:
            with open(filename, 'w', newline='') as f:
                writer = csv.writer(f)
                # Write CSV header
                writer.writerow(['Ticker', 'Quantity', 'Price_per_Share', 'Total_Investment'])
                # Write data rows
                for ticker, data in portfolio.items():
                    writer.writerow([ticker, data['quantity'], data['price'], data['value']])
                # Write total value
                writer.writerow(['TOTAL', '', '', total_value])
            print(f" Results successfully saved to '{filename}'.")
        except Exception as e:
            print(f" File saving error: {e}")

# Main execution block
if __name__ == "__main__":
    portfolio, total_value = calculate_portfolio_value()
    display_and_save(portfolio, total_value)
    