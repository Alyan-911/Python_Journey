from tabulate import tabulate

TRANSACTION_TYPES = ("income", "expense")
categories = set()
transactions = []


def add_transaction(amount, category, description="No description", transaction_type="expense", **kwargs):
    record = {
        "type": transaction_type,
        "amount": amount,
        "category": category,
        "description": description,
    }
    record.update(kwargs)
    transactions.append(record)
    categories.add(category)
    return record


def calculate_total(*amounts):
    return sum(amounts)


def calculate_balance():
    income = calculate_total(*[t["amount"] for t in transactions if t["type"] == "income"])
    expenses = calculate_total(*[t["amount"] for t in transactions if t["type"] == "expense"])
    return income, expenses, income - expenses


def summarize_by_category():
    summary = {}
    for t in transactions:
        if t["type"] == "expense":
            summary[t["category"]] = summary.get(t["category"], 0) + t["amount"]
    return summary


def display_report():
    if not transactions:
        print("No transactions yet.")
        return
    rows = [[t["type"].title(), t["amount"], t["category"], t["description"]] for t in transactions]
    print("\nTRANSACTIONS")
    print(tabulate(rows, headers=["Type", "Amount", "Category", "Description"], tablefmt="grid", floatfmt=".2f"))
    income, expenses, balance = calculate_balance()
    totals = [["Total Income", income], ["Total Expenses", expenses], ["Balance", balance]]
    print("\nSUMMARY")
    print(tabulate(totals, headers=["Item", "Amount"], tablefmt="grid", floatfmt=".2f"))
    category_rows = [[category, total] for category, total in summarize_by_category().items()]
    print("\nSPENDING BY CATEGORY")
    print(tabulate(category_rows, headers=["Category", "Spent"], tablefmt="grid", floatfmt=".2f"))


def get_transaction(transaction_type):
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount.")
        return
    if amount <= 0:
        print("Invalid amount.")
        return
    category = input("Category: ").strip().title()
    if not category:
        print("Category cannot be empty.")
        return
    description = input("Description: ").strip() or "No description"
    add_transaction(amount, category, description, transaction_type)
    print(f"{transaction_type.title()} added.")


def main():
    while True:
        print("\n1. Add income")
        print("2. Add expense")
        print("3. View full report")
        print("4. View balance")
        print("5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            get_transaction("income")
        elif choice == "2":
            get_transaction("expense")
        elif choice == "3":
            display_report()
        elif choice == "4":
            income, expenses, balance = calculate_balance()
            print(f"Income: {income:.2f} | Expenses: {expenses:.2f} | Balance: {balance:.2f}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


main()
