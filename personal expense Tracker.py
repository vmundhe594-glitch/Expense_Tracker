
class expense:
    def __init__(self,Amount,category,Description,Date):
       self.Amount=Amount
       self.category=category
       self.Description=Description
       self.Date=Date

    def display(self):
        print("Amount:",self.Amount)
        print("category:",self.category)
        print("Description:",self.Description)
        print("Date:",self.Date)

class Expensetracker:
    def __init__(self):
     self.expenses=[]

    def add_expense(self):
      try:
          Amount=float(input("Enter Amount:"))
          if Amount <=0:
            print("Amount must be greater than 0.")
            return

          category=input("Enter category:")
          description=input("Enter description:")
          date=input("Enter date:")

          new_expense=expense(Amount,category,description,date)
          self.expenses.append(new_expense)
          print("Expense added successfully!")
      except ValueError:
       print("Invalid amount!")

    def view_expense(self):
      if len(self.expenses)==0:
        print("No expenses found.")
        return
      
      for i  in range(len(self.expenses)):
        print("\nexpense",i+1)
        self.expenses[i].display()
      
    def calculate_total(self):
        if len(self.expenses)==0:
          print("No expenses found.")
          return
        total=0
        for expense in self.expenses:
            total=total+expense.Amount
        print("total  expense:",total)

    def  highest_expenses(self):
     if len(self.expenses)==0:
      print("No expenses found.")
      return
      
     highest=self.expenses[0]
     for expense in self.expenses:
       if expense.Amount>highest.Amount:
         highest=expense

       print("Highest Expense")
       highest.display()

    def search_by_category(self):
      category=input("Enter a Category")
      found=False
      for expense in self.expenses:
        if expense.category.lower()==category.lower():
         expense.display()
         found=True
      if not found:
        print("No expense found in this category.")
            
    def delete_expense(self):
     if len(self.expenses)==0:
       print("No expenses found.")
       return
     for i in range(len(self.expenses)):
      print("\nExpense",i+1)
      self.expenses[i].display()
     try:
       delete=int(input("Enter expense number to delete:"))
       if delete < 1 or delete > len(self.expenses):
        print("Invalid expense number.")
        return
       self.expenses.pop(delete-1)  
       print("Expense deleted successfully!")
     except ValueError:
      print("please enter a valid number.")
tracker=Expensetracker()

while True:
   print("""
      1.Add Expense
      2.view expense
      3.calculate Total
      4.Highest Expense
      5.search by category
      6.Delete Expense
      7.Exit
      """)
   choice = input("Enter your choice: ")
   if choice == "1":
    tracker.add_expense()

   elif choice == "2":
    tracker.view_expense()

   elif choice == "3":
    tracker.calculate_total()

   elif choice == "4":
    tracker.highest_expenses()

   elif choice == "5":
    tracker.search_by_category()

   elif choice == "6":
    tracker.delete_expense()

   elif choice == "7":
    print("Exit")
    break
print("Expense deleted successfully!")

