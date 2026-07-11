from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("To-Do List")
root.geometry("500x600")
root.configure(bg="#1e1e2f")
root.resizable(False, False)

tasks = []

title = Label(
    root,
    text="📝 TO-DO LIST",
    font=("Segoe UI", 20, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=15)

task_entry = Entry(
    root,
    font=("Segoe UI", 14),
    width=30
)
task_entry.pack(pady=10)

listbox = Listbox(
    root,
    font=("Segoe UI", 13),
    width=40,
    height=15,
    selectbackground="#4CAF50",
    activestyle="none"
)
listbox.pack(pady=10)


def refresh_list():
    listbox.delete(0, END)
    for task in tasks:
        listbox.insert(END, task)


def add_task():
    task = task_entry.get().strip()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task!")
        return

    tasks.append(task)
    refresh_list()
    task_entry.delete(0, END)


def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        refresh_list()
    except:
        messagebox.showwarning("Warning", "Select a task first!")


def mark_done():
    try:
        index = listbox.curselection()[0]

        if not tasks[index].startswith("✔ "):
            tasks[index] = "✔ " + tasks[index]

        refresh_list()

    except:
        messagebox.showwarning("Warning", "Select a task first!")
def edit_task():
    try:
        index = listbox.curselection()[0]
        new_task = task_entry.get().strip()

        if new_task == "":
            messagebox.showwarning("Warning", "Enter updated task!")
            return

        tasks[index] = new_task
        refresh_list()
        task_entry.delete(0, END)

    except:
        messagebox.showwarning("Warning", "Select a task first!")


button_frame = Frame(root, bg="#1e1e2f")
button_frame.pack(pady=15)

Button(
    button_frame,
    text="Add",
    width=10,
    bg="#4CAF50",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    command=add_task
).grid(row=0, column=0, padx=5, pady=5)

Button(
    button_frame,
    text="Edit",
    width=10,
    bg="#2196F3",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    command=edit_task
).grid(row=0, column=1, padx=5, pady=5)

Button(
    button_frame,
    text="Done",
    width=10,
    bg="#FF9800",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    command=mark_done
).grid(row=1, column=0, padx=5, pady=5)

Button(
    button_frame,
    text="Delete",
    width=10,
    bg="#F44336",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    command=delete_task
).grid(row=1, column=1, padx=5, pady=5)
def clear_tasks():
    if messagebox.askyesno("Clear All", "Do you want to delete all tasks?"):
        tasks.clear()
        refresh_list()


Button(
    root,
    text="Clear All",
    width=25,
    bg="#9C27B0",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    command=clear_tasks
).pack(pady=10)


root.mainloop()