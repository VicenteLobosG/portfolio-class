from datetime import date


class Stock:
    # Stock class represents a stock with its name and a list of available prices over time.
    # name: The name of the stock.
    # available_prices: A list of tuples, where each tuple contains a price (float) and the date (date) it was available.
    
    name: str
    _available_prices: list[tuple[float, date]] 

    def __init__(self, name: str, last_available_prices: list[tuple[float, date]]):
        self.name = name
        self._available_prices = last_available_prices

    def get_current_price(self) -> float:
        # Returns the most recent price of the stock.
        return self._available_prices[-1][0]


class AllocatedStock:
    # AllocatedStock class represents a stock along with its allocation in a portfolio.
    # stock: Stock
    # allocation: The allocation (float) of the stock that should be in the portfolio.

    stock: Stock
    allocation: float

    def __init__(self, stock: Stock, allocation: float):
        self.stock = stock
        self.allocation = allocation


class StockQuantity:
    # StockQuantity class represents a stock along with the quantity of shares held.
    # stock: Stock
    # quantity: The quantity (float) of shares held.

    stock: Stock
    quantity: float

    def __init__(self, stock: Stock, quantity: float):
        self.stock = stock
        self.quantity = quantity


class Portfolio:
    # Portfolio class represents a collection of allocated stocks.
    # allocated_stocks: A list of AllocatedStock objects.

    allocated_stocks: list[AllocatedStock]
    stocks_quantity: list[StockQuantity]

    def __init__(self, allocated_stocks: list[AllocatedStock], stocks_quantity: list[StockQuantity]):
        self.allocated_stocks = allocated_stocks
        self.stocks_quantity = stocks_quantity

    def rebalance(self) -> list[dict]:

        # Calculate the current total portfolio value
        total_value = sum(
            stock.quantity * stock.stock.get_current_price()
            for stock in self.stocks_quantity
        )

        transactions = []

        for allocated in self.allocated_stocks:

            stock = allocated.stock
            current_price = allocated.stock.get_current_price()
            current_stock_quantity = next((sq for sq in self.stocks_quantity if sq.stock.name == stock.name), StockQuantity(stock, 0))

            # Calculate the current and target values of this stock
            current_value = current_stock_quantity.quantity * current_price
            target_value = total_value * allocated.allocation

            # Calculate how much money needs to be invested or withdrawn
            difference = target_value - current_value

            if difference == 0:
                continue

            action = "BUY" if difference > 0 else "SELL"

            # Calculate the number of shares to buy or sell
            quantity = abs(difference) / current_price

            transactions.append({
                "stock": stock.name,
                "action": action,
                "quantity": quantity,
                "amount": abs(difference)
            })

        return transactions