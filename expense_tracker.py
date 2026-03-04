expenses = []

while True:
    entry = input("Enter expense amount (or type 'done' to finish): ")

    if entry.lower() == "done":
        break

    amount = float(entry)
    expenses.append(amount)

total = sum(expenses)

print("Expenses entered:", expenses)
print("Total spending:", total)
