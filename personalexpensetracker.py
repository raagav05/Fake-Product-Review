import mysql.connector
from datetime import datetime

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="2123sira",
        database="expense_tracker"
    )

def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            amount DECIMAL(10, 2),
            description VARCHAR(255),
            category VARCHAR(100),
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
                ON UPDATE CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def add_expense(amount, description, category):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO expenses (amount, description, category)
        VALUES (%s, %s, %s)
    """, (amount, description, category))
    conn.commit()
    conn.close()
    print("Expense added successfully!")

def view_expenses():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    if expenses:
        for expense in expenses:
            print(f"ID: {expense[0]}, Amount: {expense[1]}, Description: {expense[2]}, "
                  f"Category: {expense[3]}, Date: {expense[4]}")
    else:
        print("No expenses found.")

    conn.close()

def delete_expense(expense_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id = %s", (expense_id,))
    conn.commit()
    conn.close()
    print(f"Expense with ID {expense_id} deleted successfully!")

def update_expense(expense_id, amount, description, category):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE expenses
        SET amount = %s, description = %s, category = %s
        WHERE id = %s
    """, (amount, description, category, expense_id))
    conn.commit()
    conn.close()
    print(f"Expense with ID {expense_id} updated successfully!")

def view_total_by_category(category):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) FROM expenses WHERE category = %s", (category,))
    total = cursor.fetchone()[0]

    if total:
        print(f"Total expenses in category '{category}': {total}")
    else:
        print(f"No expenses found in category '{category}'.")

    conn.close()

def main():
    create_table()

    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. View Total by Category")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = float(input("Enter the amount: "))
            description = input("Enter the description: ")
            category = input("Enter the category: ")
            add_expense(amount, description, category)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            expense_id = int(input("Enter the expense ID to update: "))
            amount = float(input("Enter the new amount: "))
            description = input("Enter the new description: ")
            category = input("Enter the new category: ")
            update_expense(expense_id, amount, description, category)

        elif choice == "4":
            expense_id = int(input("Enter the expense ID to delete: "))
            delete_expense(expense_id)

        elif choice == "5":
            category = input("Enter the category to view total: ")
            view_total_by_category(category)

        elif choice == "6":
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")

main()
