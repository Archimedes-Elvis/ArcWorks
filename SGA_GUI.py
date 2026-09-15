import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np

# DATA STORAGE
marks_data = []
student_data = []

def add_student():
    name = entry_name.get().strip() # Get the name from the entry widget and remove leading/trailing whitespace
    try:
        m1 = int(entry_maths.get())
        m2 = int(entry_english.get())
        m3 = int(entry_science.get())
    except ValueError:
        messagebox.showerror("Error", "Scores must be numbers (0-100)")
        return

    if not name:
        messagebox.showerror("Error", "Enter student name")
        return

    # ADD TO OUR LIST
    student_data.append(name)
    marks_data.append([m1, m2, m3])

    # CLEAR THE ENTRY FIELDS
    entry_name.delete(0, tk.END)
    entry_maths.delete(0, tk.END)
    entry_english.delete(0, tk.END)
    entry_science.delete(0, tk.END)

    update_table()


def update_table():
    # convert to numpy array for calculations
    if not marks_data:
        return

    marks_np = np.array(marks_data)
    student_avg = np.mean(marks_np, axis=1)

    # clear table
    for row in table.get_children():
        table.delete(row)

    # insert new data
    for index, name in enumerate(student_data):
        avg = student_avg[index]
        mx = np.max(marks_np[index])
        mn = np.min(marks_np[index])
        grade = "A" if avg >= 80 else "B" if avg >= 70 else "C" if avg >= 60 else "D"
        table.insert("", tk.END, values=(name, marks_np[index][0], marks_np[index][1], marks_np[index][2], f"{avg:.2f}", mx, mn, grade))


    # update class stats
    subject_avg = np.mean(marks_np, axis=0)
    label_stats.config(text=f"Class Averages - Math: {subject_avg[0]:.2f}, English: {subject_avg[1]:.2f}, Science: {subject_avg[2]:.2f}")


# GUI SETUP
root = tk.Tk()
root.title("Grade Analyzer - NumPy + Tkinter")
root.geometry("700x400")

form = tk.Frame(root, pady=10)
form.pack()

tk.Label(form, text="Name").grid(row=0, column=0)
tk.Label(form, text="Maths").grid(row=0, column=1)
tk.Label(form, text="English").grid(row=0, column=2)
tk.Label(form, text="Science").grid(row=0, column=3)

entry_name = tk.Entry(form, width=15)
entry_maths = tk.Entry(form, width=8)
entry_english = tk.Entry(form, width=8)
entry_science = tk.Entry(form, width=8)

entry_name.grid(row=1, column=0, padx=5) 
entry_maths.grid(row=1, column=1, padx=5)
entry_english.grid(row=1, column=2, padx=5)
entry_science.grid(row=1, column=3, padx=5)

tk.Button(form, text="Add Student", command=add_student, bg="#2d7ef5", fg="white").grid(row=1, column=4, padx=10) # Add Student button

# TABLE
# The codes below create a table to display the student data and their grades. The table has columns for Name, Maths, English, Science, Average, Max, Min, and Grade. It uses the Treeview widget from the ttk module of tkinter. The table is packed into the main window and will expand to fill the available space.
columns = ("Name", "Maths", "English", "Science", "Average", "Max", "Min", "Grade")
table = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    table.heading(col, text=col)
    table.column(col, width=80, anchor="center")
table.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)



label_stats = tk.Label(root, text="No data yet", font=("Arial", 10, "bold"))
label_stats.pack()

root.mainloop()
