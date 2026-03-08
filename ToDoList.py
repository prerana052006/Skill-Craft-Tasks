import tkinter as tk
from tkinter import messagebox

# Create window
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x400")

tasks = []

# Functions
def add_task():
    task = task_entry.get()
    if task != "":
        tasks.append(task)
        listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        tasks.pop(selected)
    except:
        messagebox.showwarning("Warning", "Select a task to delete!")

def edit_task():
    try:
        selected = listbox.curselection()[0]
        new_task = task_entry.get()
        listbox.delete(selected)
        listbox.insert(selected, new_task)
        tasks[selected] = new_task
        task_entry.delete(0, tk.END)
    except:
        messagebox.showwarning("Warning", "Select a task to edit!")

# Entry box
task_entry = tk.Entry(root, width=30)
task_entry.pack(pady=10)

# Buttons
add_btn = tk.Button(root, text="Add Task", command=add_task)
add_btn.pack()

edit_btn = tk.Button(root, text="Edit Task", command=edit_task)
edit_btn.pack()

delete_btn = tk.Button(root, text="Delete Task", command=delete_task)
delete_btn.pack()

# Listbox
listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=20)

root.mainloop()
