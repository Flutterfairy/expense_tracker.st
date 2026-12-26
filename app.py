import sqlite3
import streamlit as st

# Connecting to database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Creating table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL
)
""")
conn.commit()


# Function to add expense
def add_expense(amount):
    cursor.execute(
        "INSERT INTO expenses (amount) VALUES (?)",
        (amount,)
    )
    conn.commit()


# Function to view expenses
def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    return cursor.fetchall()


# Function to search expense
def search_expense(amount):
    cursor.execute(
        "SELECT * FROM expenses WHERE amount = ?",
        (amount,)
    )
    return cursor.fetchall()


# Function to delete expense
def delete_expense(expense_id):
    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )
    conn.commit()
    return cursor.rowcount


# Function to calculate total
def total_expenses():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    result = cursor.fetchone()[0]

    if result is None:
        return 0
    return result


# STREAMLIT APPLICATION

st.title("💰 Expense Tracker")
st.write("Manage your daily expenses easily!")

st.divider()


# 1. ADD EXPENSE

st.subheader("1. Add Expense")

amount = st.number_input(
    "Enter amount:",
    min_value=0.0,
    step=1.0
)

if st.button("Add Expense"):
    if amount > 0:
        add_expense(amount)
        st.success("Expense added successfully!")
    else:
        st.warning("Please enter a valid amount.")


st.divider()


# 2. VIEW EXPENSES

st.subheader("2. View All Expenses")

if st.button("View Expenses"):

    expenses = view_expenses()

    if len(expenses) == 0:
        st.info("No expenses found.")

    else:
        for expense in expenses:
            st.write(
                "ID:", expense[0],
                "| Amount: ₹", expense[1]
            )


st.divider()


# 3. SEARCH EXPENSE

st.subheader("3. Search Expenses")

search_amount = st.number_input(
    "Enter amount to search:",
    min_value=0.0,
    step=1.0,
    key="search"
)

if st.button("Search"):

    result = search_expense(search_amount)

    if len(result) > 0:

        for expense in result:
            st.success(
                f"Amount found: ₹{expense[1]} "
                f"(ID: {expense[0]})"
            )

    else:
        st.warning("Amount not found!")


st.divider()


# 4. DELETE EXPENSE

st.subheader("4. Delete Expense")

delete_id = st.number_input(
    "Enter expense ID to delete:",
    min_value=1,
    step=1
)

if st.button("Delete Expense"):

    result = delete_expense(delete_id)

    if result > 0:
        st.success("Expense deleted!")
    else:
        st.warning("Expense not found!")


st.divider()


# 5. TOTAL EXPENSES

st.subheader("5. Total Spending")

total = total_expenses()

st.metric("Total Amount Spent", f"₹{total:.2f}")

conn.close()