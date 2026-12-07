# Saroj KC
# 12/06/2026
# P5LAB
# This program simulates a self-checkout machine. It generates a
# random purchase amount, accepts payment from the customer,
# calculates change owed, and displays the change in dollars,
# quarters, dimes, nickels, and pennies.

import random

def disperse_change(change):
    # Convert to pennies
    change = round(change * 100)

    dollars = change // 100
    change = change % 100

    quarters = change // 25
    change = change % 25

    dimes = change // 10
    change = change % 10

    nickels = change // 5
    change = change % 5

    pennies = change

    if dollars > 0:
        print(f"{dollars} Dollar{'s' if dollars != 1 else ''}")

    if quarters > 0:
        print(f"{quarters} Quarter{'s' if quarters != 1 else ''}")

    if dimes > 0:
        print(f"{dimes} Dime{'s' if dimes != 1 else ''}")

    if nickels > 0:
        print(f"{nickels} Nickel{'s' if nickels != 1 else ''}")

    if pennies > 0:
        print(f"{pennies} Penn{'ies' if pennies != 1 else 'y'}")


def main():
    amount_owed = round(random.uniform(0.01, 100.00), 2)

    print(f"You owe ${amount_owed:.2f}")

    cash = float(input("How much cash will you put in the self-checkout? "))

    change = round(cash - amount_owed, 2)

    print(f"Change is: ${change:.2f}")
    print()

    disperse_change(change)


main()