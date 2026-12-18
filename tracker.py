# Expense Tracker - Installment 6: Every Job a Function
# Author: Prince Diether M. Sampang
# Every job lives in its own function; each expense is a record in a list.


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Print the closing footer."""
    print("-" * 40)
    print("Made by: Prince Diether M. Sampang | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for an amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense, add it to the list and print its size."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    record = {"item": item, "amount": amount, "category": category}
    expenses.append(record)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for record in expenses:
            print(f"  {number}. {record['item']} ({record['category']}):\t${record['amount']}")
            number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    subtotal = 0
    count = 0
    for record in expenses:
        subtotal += record["amount"]
        count += 1
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")
    if total > budget:
        print(f"  Over budget by ${total - budget}!")
    elif left < budget * 0.10:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the whole tracker."""
    print_banner()
    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    expenses = []
    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()