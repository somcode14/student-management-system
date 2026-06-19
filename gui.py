import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "students.json"

# ------------------------
# File Functions
# ------------------------

def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            try:
                return json.load(file)
            except:
                return []
    return []

def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

# ------------------------
# Student Functions
# ------------------------

def add_student():
    name = name_entry.get()
    roll = roll_entry.get()
    course = course_entry.get()

    if not name or not roll or not course:
        messagebox.showerror("Error", "Please fill all fields")
        return

    student = {
        "name": name,
        "roll": roll,
        "course": course
    }

    students.append(student)
    save_students()
    refresh_table()

    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)

    messagebox.showinfo("Success", "Student Added")

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)

    for student in students:
        tree.insert(
            "",
            tk.END,
            values=(
                student["name"],
                student["roll"],
                student["course"]
            )
        )

def search_student():
    roll = search_entry.get()

    for row in tree.get_children():
        tree.delete(row)

    found = False

    for student in students:
        if student["roll"] == roll:
            tree.insert(
                "",
                tk.END,
                values=(
                    student["name"],
                    student["roll"],
                    student["course"]
                )
            )
            found = True

    if not found:
        messagebox.showwarning("Not Found", "Student Not Found")

def show_all():
    refresh_table()

def delete_student():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select a student")
        return

    values = tree.item(selected[0])["values"]
    roll = str(values[1])

    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            break

    save_students()
    refresh_table()

    messagebox.showinfo("Deleted", "Student Deleted")

# ------------------------
# Main Window
# ------------------------

students = load_students()

root = tk.Tk()
root.title("Student Management System")
root.geometry("900x600")

title = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 20, "bold")
)
title.pack(pady=10)

# ------------------------
# Input Frame
# ------------------------

input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Name").grid(row=0, column=0, padx=5)
name_entry = tk.Entry(input_frame)
name_entry.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Roll").grid(row=0, column=2, padx=5)
roll_entry = tk.Entry(input_frame)
roll_entry.grid(row=0, column=3, padx=5)

tk.Label(input_frame, text="Course").grid(row=0, column=4, padx=5)
course_entry = tk.Entry(input_frame)
course_entry.grid(row=0, column=5, padx=5)

add_btn = tk.Button(
    input_frame,
    text="Add Student",
    command=add_student
)
add_btn.grid(row=0, column=6, padx=10)

# ------------------------
# Search Frame
# ------------------------

search_frame = tk.Frame(root)
search_frame.pack(pady=10)

tk.Label(search_frame, text="Search Roll").pack(side=tk.LEFT)

search_entry = tk.Entry(search_frame)
search_entry.pack(side=tk.LEFT, padx=5)

tk.Button(
    search_frame,
    text="Search",
    command=search_student
).pack(side=tk.LEFT)

tk.Button(
    search_frame,
    text="Show All",
    command=show_all
).pack(side=tk.LEFT, padx=5)

# ------------------------
# Table
# ------------------------

columns = ("Name", "Roll", "Course")

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings"
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=200)

tree.pack(fill="both", expand=True, padx=20, pady=20)

# ------------------------
# Delete Button
# ------------------------

delete_btn = tk.Button(
    root,
    text="Delete Selected Student",
    command=delete_student
)

delete_btn.pack(pady=10)

refresh_table()

root.mainloop()