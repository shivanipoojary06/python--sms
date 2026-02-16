import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from visualization import show_chart  # call chart functions here

def dashboard_window(username):
    dash = tk.Toplevel()
    dash.title("Student Management System")
    dash.state('zoomed')

    tk.Label(dash, text=f"Welcome, {username}!", font=('Calibri', 20, 'bold'),
             bg='#f0f0f0').pack(fill='x')

    # Manage Students Frame
    manage_frame = tk.LabelFrame(dash, text="Manage Students")
    manage_frame.pack(side='left', fill='y', padx=10, pady=10)

    labels = ["Roll No.", "Name", "Email", "Gender", "Contact", "D.O.B", "Address"]
    entries = {}
    for i, label in enumerate(labels):
        tk.Label(manage_frame, text=label).grid(row=i, column=0, padx=5, pady=5, sticky='e')
        entry = tk.Entry(manage_frame)
        entry.grid(row=i, column=1, padx=5, pady=5)
        entries[label] = entry

    student_data = [] 

    # Buttons: Add, Update, Delete, Clear
    def add_student():
        data = [entries[label].get() for label in labels]
        if not data[0]:
            messagebox.showerror("Error", "Roll No. is required.")
            return
        student_data.append(data)
        populate_tree()
        clear_entries()
        messagebox.showinfo("Success", "Student added successfully!")

    def update_student():
        selected = tree.selection()
        if not selected: return messagebox.showerror("Error", "Select a record to update.")
        idx = int(selected[0])
        student_data[idx] = [entries[label].get() for label in labels]
        populate_tree()
        clear_entries()
        messagebox.showinfo("Success", "Student updated successfully!")

    def delete_student():
        selected = tree.selection()
        if not selected: return messagebox.showerror("Error", "Select a record to delete.")
        idx = int(selected[0])
        del student_data[idx]
        populate_tree()
        clear_entries()
        messagebox.showinfo("Success", "Student deleted successfully!")

    def clear_entries():
        for entry in entries.values():
            entry.delete(0, tk.END)

    btn_frame = tk.Frame(manage_frame)
    btn_frame.grid(row=7, column=0, columnspan=2, pady=10)
    tk.Button(btn_frame, text="Add", command=add_student, width=12).pack(side='left', padx=5)
    tk.Button(btn_frame, text="Update", command=update_student, width=12).pack(side='left', padx=5)
    tk.Button(btn_frame, text="Delete", command=delete_student, width=12).pack(side='left', padx=5)
    tk.Button(btn_frame, text="Clear", command=clear_entries, width=12).pack(side='left', padx=5)

    # Search box
    search_frame = tk.Frame(dash)
    search_frame.pack(fill='x', padx=10, pady=5)
    tk.Label(search_frame, text="Search:").pack(side='left', padx=5)
    search_var = tk.StringVar()
    search_entry = tk.Entry(search_frame, textvariable=search_var)
    search_entry.pack(side='left', padx=5)
    def search_students(*args):
        query = search_var.get().lower()
        for row in tree.get_children(): tree.delete(row)
        for i, student in enumerate(student_data):
            if any(query in str(field).lower() for field in student):
                tree.insert("", "end", iid=i, values=student)
    search_var.trace("w", search_students)

    # Table
    columns = tuple(range(len(labels)))
    tree = ttk.Treeview(dash, columns=columns, show="headings")
    for i, col in enumerate(columns):
        tree.heading(col, text=labels[i])
        tree.column(col, width=120)
    tree.pack(fill='both', expand=True, padx=10, pady=10)
    def populate_tree():
        for row in tree.get_children(): tree.delete(row)
        for i, student in enumerate(student_data):
            tree.insert("", "end", iid=i, values=student)

    # Row select
    def on_tree_select(event):
        selected = tree.selection()
        if selected:
            values = tree.item(selected[0])['values']
            for i, label in enumerate(labels):
                entries[label].delete(0, tk.END)
                entries[label].insert(0, values[i])
    tree.bind("<<TreeviewSelect>>", on_tree_select)

    # Right panel: Charts & Logout
    right_frame = tk.Frame(dash, bg="#f0f0f0")
    right_frame.pack(side='right', fill='y', padx=20, pady=20)
    tk.Label(right_frame, text="Actions", font=('Calibri', 16, 'bold'), bg="#f0f0f0").pack(pady=(0,10))
    tk.Button(right_frame, text="Show Charts", width=20, bg='#57a1f8', fg='white',
              command=lambda: show_chart(student_data), cursor='hand2').pack(pady=(0,5))
    tk.Button(right_frame, text="Logout", width=20, bg='red', fg='white',
              command=dash.destroy, cursor='hand2').pack(pady=(5,0))