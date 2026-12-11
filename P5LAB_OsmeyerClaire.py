# Claire Osmeyer
# December 10, 2026
# P5LAB - Self-Checkout
# Simulate a cash purchase and show the bills and coins needed for change.
#
# Pseudocode:
# 1. Generate a random purchase total and display it.
# 2. Ask for a cash amount until the payment covers the purchase.
# 3. Subtract the total from the payment and display the change.
# 4. Pass the change to disperse_change and convert it to whole cents.
# 5. Count each denomination from largest to smallest using the cents left.

import math
import random


def disperse_change(change: float) -> None:
    cents = round(change * 100)
    if cents == 0:
        print("Exact payment. No change due.")
        return

    denominations = [
        (100, "dollar", "dollars"),
        (25, "quarter", "quarters"),
        (10, "dime", "dimes"),
        (5, "nickel", "nickels"),
        (1, "penny", "pennies"),
    ]
    for value, singular, plural in denominations:
        count, cents = divmod(cents, value)
        if count > 0:
            label = singular if count == 1 else plural
            print(f"{count} {label}")


def main():
    total = round(random.uniform(0.01, 100.00), 2)
    print("Claire Osmeyer | Self-Checkout")
    print(f"Total owed: ${total:.2f}")

    while True:
        try:
            cash = float(input("Enter the total cash payment: $"))
        except ValueError:
            print("Enter a dollar amount, such as 20.00.")
            continue
        if not math.isfinite(cash * 100) or round(cash, 2) != cash:
            print("Enter a dollar amount with at most two decimal places.")
        elif cash < total:
            print(f"Please enter a total payment of at least ${total:.2f}.")
        else:
            break

    change = round(cash - total, 2)
    print(f"\nChange owed: ${change:.2f}")
    disperse_change(change)


if __name__ == "__main__":
    main()
