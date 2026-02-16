import tkinter as tk
import pandas as pd
import matplotlib.pyplot as plt
from tkinter import messagebox


def show_chart(student_data):
    if not student_data:
        messagebox.showinfo("Info", "No data to visualize")
        return

    # popup window
    win = tk.Toplevel()
    win.title("Select Chart")
    win.geometry("220x150")
    win.resizable(False, False)

    tk.Label(win, text="Choose Chart Type", font=("Calibri", 12, "bold")).pack(pady=10)

    tk.Button(
        win,
        text="Pie Chart",
        width=15,
        command=lambda: [draw_pie(student_data), win.destroy()]
    ).pack(pady=5)

    tk.Button(
        win,
        text="Bar Chart",
        width=15,
        command=lambda: [draw_bar(student_data), win.destroy()]
    ).pack(pady=5)


def draw_pie(student_data):
    df = pd.DataFrame(student_data, columns=[
        "Roll No.", "Name", "Email", "Gender", "Contact", "D.O.B", "Address"
    ])

    gender_count = df["Gender"].value_counts()
    gender_count.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Gender Distribution")
    plt.ylabel("")
    plt.show()


def draw_bar(student_data):
    df = pd.DataFrame(student_data, columns=[
        "Roll No.", "Name", "Email", "Gender", "Contact", "D.O.B", "Address"
    ])

    gender_count = df["Gender"].value_counts()
    gender_count.plot(kind="bar")
    plt.title("Students by Gender")
    plt.xlabel("Gender")
    plt.ylabel("Count")
    plt.show()