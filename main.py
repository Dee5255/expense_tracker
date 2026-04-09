import os
from models import ExpenseTracker
from utils import load_data, save_data

def add_expense(expense_tracker):
    expense_description = input("Enter expense description: ")
    amount = float(input("Enter expense amount: "))
    expense_tracker.add_expense(description=expense_description, amount=amount)
    print(f"Expense added successfully!")

def view_summary(expense_tracker):
    summary = expense_tracker.get_summary()
    print("\nExpense Summary:")
    for entry in summary:
        print(entry)

def main():
    expense_tracker = ExpenseTracker()
    
    if os.path.exists('expenses.json'):
        expense_tracker = load_data(os.path.join('data', 'expenses.json'))
    
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")
        
        choice = input("Select an option (1/2/3): ")
        
        if choice == '1':
            add_expense(expense_tracker)
        elif choice == '2':
            view_summary(expense_tracker)
        elif choice == '3':
            save_data(os.path.join('data', 'expenses.json'), expense_tracker.expenses)
            print("Exiting Expense Tracker.")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
```

### Explanation:

1. **Import Statements**: The script imports necessary functions and classes from `models.py` for managing expenses and `utils.py` for data handling.

2. **ExpenseTracker Class**: This class is assumed to have methods like `add_expense`, `get_summary`, etc., which are defined in `models.py`.

3. **CLI Menu**:
   - Users can add a new expense by entering a description and amount.
   - View the summary of all expenses.
   - Exit the program.

4. **Data Handling**: 
   - If an existing file `expenses.json` exists, it loads the expenses from that file using `load_data`.
   - The program saves the updated list of expenses to `expenses.json` when exiting.
