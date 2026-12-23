"""A minimal shopping cart used to practice CI."""


class Cart:
    def __init__(self):
        self.items = {}  # name -> (unit_price, quantity)

    def add(self, name, unit_price, quantity=1):
        if unit_price < 0:
            raise ValueError("price must be positive")
        if quantity <= 0:
            raise ValueError("quantity must be at least 1")
        _, current = self.items.get(name, (unit_price, 0))
        self.items[name] = (unit_price, current + quantity)

    def remove(self, name):
        del self.items[name]

    def total(self):
        return round(sum(p * q for p, q in self.items.values()), 2)

    def total_with_discount(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("percent must be between 0 and 100")
        return round(self.total() * (1 - percent / 100), 2)
