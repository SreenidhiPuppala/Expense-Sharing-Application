class Expense:
    def __init__(self, paid_by, amount, splits):
        self.paid_by = paid_by
        self.amount = amount
        self.splits = splits  # {User: share}
