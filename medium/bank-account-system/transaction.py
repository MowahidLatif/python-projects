class Transaction:
    def __init__(self, transaction_type, amount, timestamp, note, final_balance):
        self.type = transaction_type
        self.amount = amount
        self.timestamp = timestamp
        self.note = note
        self.final_balance = final_balance

    def __str__(self):
        return (
            f"[{self.timestamp}] {self.type.upper()}: ${self.amount:.2f} "
            f"| Note: {self.note} | Balance: ${self.final_balance:.2f}"
        )
