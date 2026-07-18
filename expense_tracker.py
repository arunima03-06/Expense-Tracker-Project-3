print("=" * 40)
print("        EXPENSE TRACKER")
print("=" * 40)

total = 0

while True:
    try:
        expense = float(input("Enter expense amount: ₹"))
        total += expense

        choice = input("Do you want to add another expense? (y/n): ").lower()

        if choice != "y":
            break

    except ValueError:
        print("Please enter a valid amount.")

print("\nTotal Spent: ₹", total)
print("Thank you for using Expense Tracker!")
