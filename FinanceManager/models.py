# models.py

class Transaction:
    def __init__(self, amount, category, description, t_type):
        self.amount = float(amount)
        self.category = category
        self.description = description
        self.t_type = t_type.lower()  # normalize: "income"/"expense"

    def to_dict(self):
        """Convert object into a dictionary for saving to JSON"""
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "t_type": self.t_type
        }
