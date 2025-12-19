class BalanceManager:
    def __init__(self):
        # balances[A][B] = amount → B owes A
        self.balances = {}

    def add_expense(self, expense):
        payer = expense.paid_by

        for user, share in expense.splits.items():
            if user == payer:
                continue

            self.balances.setdefault(user, {})
            self.balances.setdefault(payer, {})

            # ✅ user owes payer
            self.balances[user][payer] = self.balances[user].get(payer, 0) + share

    def remove_user(self, user):
        self.balances.pop(user, None)
        for debtor in self.balances.values():
            debtor.pop(user, None)
    def show_balances(self):
        for creditor, debtors in self.balances.items():
            for debtor, amount in debtors.items():
                print(f"{debtor.name} owes {creditor.name}: ₹{amount}")

    def simplify(self):
        net = {}

        for creditor, debtors in self.balances.items():
            for debtor, amount in debtors.items():
                net[creditor] = net.get(creditor, 0) + amount
                net[debtor] = net.get(debtor, 0) - amount

        creditors = [(u, amt) for u, amt in net.items() if amt > 0]
        debtors = [(u, -amt) for u, amt in net.items() if amt < 0]

        print("\nSimplified Balances:")
        i = j = 0
        while i < len(debtors) and j < len(creditors):
            d_user, d_amt = debtors[i]
            c_user, c_amt = creditors[j]

            settle = min(d_amt, c_amt)
            print(f"{d_user.name} pays {c_user.name}: ₹{settle}")

            debtors[i] = (d_user, d_amt - settle)
            creditors[j] = (c_user, c_amt - settle)

            if debtors[i][1] == 0:
                i += 1
            if creditors[j][1] == 0:
                j += 1
