import datetime
import csv
class Expense:
  def __init__(self, category, amount, date=None):
    self.category = category
    self.amount = amount
    # Set default date if not provided
    if date is None:
        self.date = datetime.datetime.now().strftime('%Y-%m-%d')
    else:
        self.date = date
    def __str__(self):
        return f"{self.date} | {self.category}: ${self.amount:.2f}"
class ExpenseManager:
    def __init__(self):
        self.expenses = []  
    def add_expense(self, category, amount, date=None):
         new_expense = Expense(category, amount, date)
         self.expenses.append(new_expense)
    def view_expenses(self):
        if not self.expenses:
            print("No expenses yet!")
        for expense in self.expenses:
            print(expense)
    def category_summary(self):
         expes_directory ={"category":"amount"}
         if not self.expenses:
            print("No expenses to summarize!")
         else:
            for expense in self.expenses:
               category = expense.category
               amount = expense.amount 
               # Add to existing total or create new entry
               if category in expes_directory:
                  expes_directory[category] += amount
               else:
                expes_directory[category] = amount
         print(expes_directory)
    def save_to_csv(self, filename='expenses.csv'):
       with open(filename, 'w', newline='') as file:
          writer = csv.writer(file)
          writer.writerow(['category', 'amount', 'date'])
          for expense in self.expenses:
                    writer.writerow([expense.category, expense.amount, expense.date])
    def load_from_csv(self, filename='expenses.csv'):

            self.expenses = []
            
            with open(filename, 'r') as file:
                reader = csv.reader(file)
                next(reader)  
                loaded_count = 0
                for row in reader:
                    if len(row) == 3:  # Make sure row has 3 values
                        category, amount, date = row
                        # Create expense and add to list
                        expense = Expense(category, float(amount), date)
                        self.expenses.append(expense)
                        loaded_count += 1
                    else:
                        print(f"Skipping malformed row: {row}")
manager = ExpenseManager()
print("Welcome!, follow the steps to fill Expenses file")
category = input("Enter Expense category: ")
amount = float(input("Enter Expense amount: "))
manager.add_expense(category, amount)
ask = input("do you have more expences: ")
while ask == "yes" or ask =="Yes":
    category = input("Enter Expense category: ")
    amount = float(input("Enter Expense amount: "))
    manager.add_expense(category, amount)
    ask = input("do you have more expences: ")
manager.save_to_csv() 
manager.category_summary()
manager.load_from_csv()  # Loads from expenses.csv by default
print("After loading:", len(manager.expenses), "expenses")

