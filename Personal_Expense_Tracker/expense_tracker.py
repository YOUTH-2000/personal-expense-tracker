# Import required libraries
from pymongo import MongoClient     # To connect and interact with MongoDB
from bson.objectid import ObjectId  # To handle MongoDB document IDs
from datetime import datetime       # To validate and handle date formats

# Expense class represents a single expense
class Expense:
    def __init__(self,description: str, amount: float, date: str):
        self.description = description
        self.amount = amount
        self.date = date

    # Convert the Expense object into a dictionary for MongoDb insertion 
    def to_dict(self):
        return{
            "description": self.description,
            "amount": self.amount,
            "date": self.date
        }

 # ExpenseTracker class handle all CRUD operations with MongoDB   
class ExpenseTracker:
    def __init__(self):
        self.client = MongoClient('localhost',27017)        # Connect to local MongoDB
        self.database = self.client["expense_tracker_db"]   # Create a database
        self.collection = self.database["expenses"]         # Create a collection to store expense

    # Add a new expense to MongoDB
    def add_Expense(self):
        description = input("Enter description:").strip()

        # Validate the amount input
        try:
            amount = float(input("Enter amount:"))
            if amount<=0:
                print("Amount must be positive")
                return
        except ValueError:
            print("Invalid amount")
            return
        
        # Validate the date input
        date = input("Enter date (YYYY-MM-DD):").strip()
        if not self.validate_date(date):
            print("Invalid date format.")
            return
        
        #Create Expense object and insert into MongoDB
        expense = Expense(description,amount,date)
        self.collection.insert_one(expense.to_dict())
        print("Expense added successfully.")

    # View all expenses from MongoDB
    def view_All_Expenses(self):
        try:
            expenses = self.collection.find()
            print("\n--------All Expenses--------\n")
            for expense in expenses:
                print(
                    f"ID: {expense['_id']}, "
                    f"Description: {expense['description']}, "
                    f"Amount: {expense['amount']}, "
                    f"Date: {expense['date']}"
                )
        except Exception as error:
            print("Error fetching expenses:", error)

    # Calculate and display the total amount of all expenses
    def view_Total_Expenses(self):
        total = 0
        for expense in self.collection.find(): # Read operation 
            total += float(expense["amount"])
        print(f"\nTotal Amount Spent:{total}")  

    # Delete an expense by ID from MongoDB
    def delete_Expense(self):
        expense_id = input("Enter the ID of the expense to delete: ")
        try:
            # Delete operation
            result = self.collection.delete_one({"_id":ObjectId( expense_id)})
            if result.deleted_count == 1:
                print(f"Expense with ID {expense_id} has been successfully deleted.")
            else:
                print(f"Expense with ID {expense_id} not found.")
            
        except Exception:
            print("Invalid Expense ID")

    # Validate the date format (YYYY-MM-DD)
    def validate_date(self,date_text):
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return True
        except ValueError:
            return False

# Main function to display menu and handle user choices   
def main():
    tracker = ExpenseTracker()

    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. View Total Expenses")
        print("4. Delete an Expense")
        print("5. Exit")

        choice = input("Enter your option: ")

        if choice == "1":
            tracker.add_Expense()
        elif choice == "2":
            tracker.view_All_Expenses()
        elif choice == "3":
            tracker.view_Total_Expenses()
        elif choice == "4":
            tracker.delete_Expense()
        elif choice == "5":
            print("Exiting application.")
            break
        else:
            print("Invalid option. Try again.")

# Program starts here
if __name__ == "__main__":
    main()


    
        

        
      
