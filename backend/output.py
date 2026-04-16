  def __init__(self, amount, category, t_type, date=None):
        self.amount = amount
        self.category = category
        self.type = t_type  # "income" or "expense"
        self.date = date if date else datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        """Convert transaction to dictionary for saving to JSON."""
        return {
            "amount": self.amount,
            "category": self.category,
            "type": self.type,
            "date": self.date,
        }