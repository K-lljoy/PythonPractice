import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import os

FILE_NAME = "expenses.txt"

# --- CREATE FILE WITH HEADERS IF IT DOESN'T EXIST ---
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        file.write("Date,Category,Amount,Note\n")

# --- FUNCTION TO ADD DATA ---
def add_expense():
    category = entry_category.get()
    amount = entry_amount.get()
    note = entry_note.get()
    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    if category == "" or amount == "":
        messagebox.showerror("Error", "Category and Amount required")
        return
    
    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Amount must be a number")
        return
    
    # Append to file
    with open(FILE_NAME, "a") as file:
        file.write("{date},{category},{amount},{note}")

    messagebox.showinfo("Success", "Expense added!")

    # Clear fields
    entry_category.delete(0, tk.END)
    entry_amount.delete(0, tk.END)
    entry_note.delete(0, tk.END)

# --- FUNCTION TO VIEW EXPENSES ---
def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.read()
    except:
        data = "No expenses found."

    # Create a new window instead of popup (better UX)
    view_window = tk.Toplevel(root)
    view_window.title("All Expenses")

    text = tk.Text(view_window, width=60, height=20)
    text.pack()

    text.insert(tk.END, data)
    text.config(state="disabled")  # Make read-only

# --- GUI SETUP ---
root = tk.Tk()
root.title("Spending Tracker")

tk.Label(root, text="Category").grid(row=0, column=0)
entry_category = tk.Entry(root)
entry_category.grid(row=0, column=1)

tk.Label(root, text="Amount").grid(row=1, column=0)
entry_amount = tk.Entry(root)
entry_amount.grid(row=1, column=1)

tk.Label(root, text="Note").grid(row=2, column=0)
entry_note = tk.Entry(root)
entry_note.grid(row=2, column=1)

tk.Button(root, text="Add Expense", command=add_expense)\
    .grid(row=3, column=0, columnspan=2, pady=5)

tk.Button(root, text="View Expenses", command=view_expenses)\
    .grid(row=4, column=0, columnspan=2, pady=5)

root.mainloop()
