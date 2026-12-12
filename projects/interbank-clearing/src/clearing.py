from collections import defaultdict
from decimal import Decimal


def calculate_net_positions(transactions):
    positions = defaultdict(Decimal)

    for sender, receiver, amount in transactions:
        amount = Decimal(str(amount))

        if amount <= 0:
            raise ValueError("Amount must be positive")

        positions[sender] -= amount
        positions[receiver] += amount

    return dict(positions)


if __name__ == "__main__":
    transactions = [
        ("Societe Generale", "Ecobank", 1000000),
        ("Ecobank", "Societe Generale", 700000),
    ]

    positions = calculate_net_positions(transactions)

    for bank, balance in positions.items():
        print(f"{bank}: {balance:+,.0f} XOF")

    assert sum(positions.values()) == 0
