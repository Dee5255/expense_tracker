# utils.py

import datetime
from typing import List, Dict

class ExpenseTracker:
    def __init__(self):
        self.expenses: List[Dict[str, any]] = []

    def add_expense(self, date: str, category: str, amount: float) -> None:
        # Adds a new expense to the tracker
        self.expenses.append({
            "date": date,
            "category": category,
            "amount": amount
        })

    def calculate_total_spent(self) -> float:
        # Calculates and returns the total amount spent by summing all expenses
        return sum(expense['amount'] for expense in self.expenses)

    def set_budget(self, budget: float) -> None:
        # Sets a new budget and clears any existing reminders
        self.budget = budget

    def get_remaining_budget(self) -> float:
        # Returns the remaining budget after subtracting total spent from budget
        return max(0, self.budget - self.calculate_total_spent())

    def generate_report(self) -> Dict[str, any]:
        # Generates and returns a report with summary statistics of expenses
        report = {
            "total_expenses": self.calculate_total_spent(),
            "remaining_budget": self.get_remaining_budget(),
            "expenses_by_category": {category: sum(expense['amount'] for expense in self.expenses if expense['category'] == category) for category in set([expense['category'] for expense in self.expenses])}
        }
        return report

    def check_expenses_within_budget(self) -> bool:
        # Checks if the current total spent is within the budget
        return self.get_remaining_budget() >= 0

    def send_email_reminder(self) -> None:
        # Sends an email reminder when expenses exceed a certain threshold
        if not self.budget or self.check_expenses_within_budget():
            return

        recipients = ["owner@example.com"]
        message = f"Hi!\nYour budget of ${self.budget:.2f} has been exceeded. Current total expenses: ${self.calculate_total_spent():.2f}"
        # Code to send email goes here
```
