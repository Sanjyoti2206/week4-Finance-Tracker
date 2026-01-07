from datetime import datetime

class Expense:
    def __init__(self, amount, category, description, date=None):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.amount = float(amount)
        self.category = category
        self.description = description
        self.date = date or datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }
