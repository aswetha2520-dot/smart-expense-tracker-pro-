






#
# # python
# import tkinter as tk
# from tkinter import ttk, messagebox
# from datetime import date
# import csv
# import os
# import matplotlib.pyplot as plt
#
# expenses = []
# dark_mode = False
#
# CSV_FILE = "expenses.csv"
#
# # Create CSV file if not exists
# if not os.path.exists(CSV_FILE):
#     with open(CSV_FILE, "w", newline="") as file:
#         writer = csv.writer(file)
#         writer.writerow(["Date", "Expense", "Category", "Amount"])
#
# # ------------------ FUNCTIONS ------------------
#
# def add_expense():
#     try:
#         expense = expense_entry.get()
#         amount = float(amount_entry.get())
#         category = category_var.get()
#         expense_date = date_entry.get()
#
#         if expense == "":
#             messagebox.showwarning("Warning", "Enter Expense Name")
#             return
#
#         expenses.append(
#             [expense_date, expense, category, amount]
#         )
#
#         expense_list.insert(
#             tk.END,
#             f"{expense_date} | {expense} | {category} | ₹{amount}"
#         )
#
#         with open(CSV_FILE, "a", newline="") as file:
#             writer = csv.writer(file)
#             writer.writerow(
#                 [expense_date, expense, category, amount]
#             )
#
#         update_total()
#
#         expense_entry.delete(0, tk.END)
#         amount_entry.delete(0, tk.END)
#
#     except ValueError:
#         messagebox.showerror(
#             "Error",
#             "Enter a valid amount"
#         )
#
#
# def update_total():
#     total = sum(float(exp[3]) for exp in expenses)
#
#     total_label.config(
#         text=f"Total Expense: ₹{total:.2f}"
#     )
#
#
# def delete_expense():
#     selected = expense_list.curselection()
#
#     if not selected:
#         return
#
#     index = selected[0]
#
#     expense_list.delete(index)
#     expenses.pop(index)
#
#     update_total()
#
#
# def search_expense():
#     keyword = search_entry.get().lower()
#
#     expense_list.delete(0, tk.END)
#
#     for exp in expenses:
#
#         if keyword in exp[1].lower():
#
#             expense_list.insert(
#                 tk.END,
#                 f"{exp[0]} | {exp[1]} | {exp[2]} | ₹{exp[3]}"
#             )
#
#
# def show_all():
#     expense_list.delete(0, tk.END)
#
#     for exp in expenses:
#
#         expense_list.insert(
#             tk.END,
#             f"{exp[0]} | {exp[1]} | {exp[2]} | ₹{exp[3]}"
#         )
#
#
# def monthly_report():
#     total = sum(float(exp[3]) for exp in expenses)
#
#     count = len(expenses)
#
#     messagebox.showinfo(
#         "Monthly Report",
#         f"Total Expenses: {count}\n\nTotal Amount: ₹{total:.2f}"
#     )
#
#
# def show_chart():
#     if len(expenses) == 0:
#         messagebox.showwarning(
#             "Warning",
#             "No data available"
#         )
#         return
#
#     categories = {}
#
#     for exp in expenses:
#
#         cat = exp[2]
#         amt = float(exp[3])
#
#         if cat not in categories:
#             categories[cat] = 0
#
#         categories[cat] += amt
#
#     plt.figure(figsize=(6, 6))
#
#     plt.pie(
#         categories.values(),
#         labels=categories.keys(),
#         autopct="%1.1f%%"
#     )
#
#     plt.title("Expense Distribution")
#
#     plt.show()
#
#
# def toggle_dark_mode():
#     global dark_mode
#
#     if not dark_mode:
#
#         root.config(bg="#2C3E50")
#
#         for widget in root.winfo_children():
#             try:
#                 widget.config(
#                     bg="#2C3E50",
#                     fg="white"
#                 )
#             except:
#                 pass
#
#         dark_mode = True
#
#     else:
#
#         root.config(bg="#E8F6F3")
#
#         for widget in root.winfo_children():
#             try:
#                 widget.config(
#                     bg="#E8F6F3",
#                     fg="black"
#                 )
#             except:
#                 pass
#
#         dark_mode = False
#
#
# # ------------------ GUI ------------------
#
# root = tk.Tk()
#
# root.title("Smart Expense Tracker Pro")
#
# root.geometry("800x700")
#
# root.config(bg="#E8F6F3")
#
# title = tk.Label(
#     root,
#     text="💰 Smart Expense Tracker Pro",
#     font=("Arial", 20, "bold"),
#     bg="#E8F6F3"
# )
#
# title.pack(pady=10)
#
# # Date
#
# tk.Label(
#     root,
#     text="Date",
#     bg="#E8F6F3"
# ).pack()
#
# date_entry = tk.Entry(root, width=30)
#
# date_entry.insert(0, str(date.today()))
#
# date_entry.pack()
#
# # Expense Name
#
# tk.Label(
#     root,
#     text="Expense Name",
#     bg="#E8F6F3"
# ).pack()
#
# expense_entry = tk.Entry(root, width=30)
#
# expense_entry.pack()
#
# # Amount
#
# tk.Label(
#     root,
#     text="Amount",
#     bg="#E8F6F3"
# ).pack()
#
# amount_entry = tk.Entry(root, width=30)
#
# amount_entry.pack()
#
# # Category
#
# tk.Label(
#     root,
#     text="Category",
#     bg="#E8F6F3"
# ).pack()
#
# category_var = tk.StringVar()
#
# category_menu = ttk.Combobox(
#     root,
#     textvariable=category_var,
#     values=[
#         "Food",
#         "Travel",
#         "Shopping",
#         "Bills",
#         "Entertainment"
#     ]
# )
#
# category_menu.current(0)
#
# category_menu.pack(pady=5)
#
# # Buttons
#
# tk.Button(
#     root,
#     text="➕ Add Expense",
#     bg="green",
#     fg="white",
#     command=add_expense
# ).pack(pady=5)
#
# tk.Button(
#     root,
#     text="❌ Delete Expense",
#     bg="red",
#     fg="white",
#     command=delete_expense
# ).pack(pady=5)
#
# # Search
#
# search_entry = tk.Entry(root, width=30)
#
# search_entry.pack(pady=5)
#
# tk.Button(
#     root,
#     text="🔍 Search",
#     command=search_expense
# ).pack()
#
# tk.Button(
#     root,
#     text="📋 Show All",
#     command=show_all
# ).pack(pady=5)
#
# # Listbox
#
# expense_list = tk.Listbox(
#     root,
#     width=90,
#     height=15
# )
#
# expense_list.pack(pady=10)
#
# # Total
#
# total_label = tk.Label(
#     root,
#     text="Total Expense: ₹0",
#     font=("Arial", 14, "bold"),
#     bg="#E8F6F3"
# )
#
# total_label.pack()
#
# # Extra Features
#
# tk.Button(
#     root,
#     text="📊 Pie Chart",
#     bg="orange",
#     command=show_chart
# ).pack(pady=5)
#
# tk.Button(
#     root,
#     text="📈 Monthly Report",
#     bg="skyblue",
#     command=monthly_report
# ).pack(pady=5)
#
# tk.Button(
#     root,
#     text="🌙 Dark Mode",
#     bg="black",
#     fg="white",
#     command=toggle_dark_mode
# ).pack(pady=5)
#
# root.mainloop()

