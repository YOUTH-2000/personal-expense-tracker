# Personal Expense Tracker 

## Project Description
This project is a console-based Personal Expense Tracker developed using Python and Object-Oriented Programming (OOP).
It uses MongoDB as the database to store expense records permanently.

## Features
- Add new expenses
- View all expenses
- Calculate total expenses
- Delete expenses by ID

## Technologies Used
- Python
- MongoDB
- PyMongo

## Project Setup & Installation

### Step 1: Start MongoDB
MongoDB must be running before starting the application.
 - If MongoDB is installed as a server, ensure the server is running.
 - If running manually, start MongoDB using the command: mongod

### Step 2: Install Dependencies
The project requires the 'pymongo' library to connect Python with MongoDB.
 - Option1: Install using 'pip' directly
    - pip install pymongo
 - Option2: Install all dependencies from a requirements.txt file
    - pip install -r requiremwnts.txt

### Step 3: Run the Application
After strating MongoDB and installing all dependencies, run the program using the command: python expense_tracker.py

## Application Menu
Personal Expense Tracker
1. Add New Expense
2. View All Expenses
3. View Total Expenses
4. Delete an Expense
5. Exit

## File Descriptions
- expense_tracker.py – Main Python source code containing classes and application logic
- requirements.txt – List of required Python libraries
- README.md – Project documentation and setup guide

## MongoDB Collection Details
Each expense is stored as a document in MongoDB with the folowing fields:
- description (string)
- amount (float)
- date (YYYY-MM-DD)
- _id (auto generated ObjectId)


## Author
Moth Moth Thet Lwin