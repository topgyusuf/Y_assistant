import tkinter as tk

FILE_NAME = "tasks.txt"

def to_do_list():
    root = tk.Tk()
    root.title("To_Do App")
    root.geometry("500x500")
    root.configure(background="#1e1e1e")

    tasks_list = []

    entry = tk.Entry(root, width=30, bg="#2c2c2c", fg="white", insertbackground="white")
    entry.pack(pady=10)

    listbox = tk.Listbox(root, width=40, height=15, bg="#2c2c2c", fg="white",
                         selectbackground="gray")
    listbox.pack(pady=10)

    def save_tasks():
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for task in tasks_list:
                f.write(task + "\n")

    def load_tasks():
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                for line in f:
                    task = line.strip()
                    if task:
                        tasks_list.append(task)
                        listbox.insert(tk.END, task)
        except FileNotFoundError:
            pass

    def add_task():
        task = entry.get().strip()

        if task != "":
            tasks_list.append(task)
            listbox.insert(tk.END, task)
            entry.delete(0, tk.END)
            save_tasks()

    def delete_task():
        selected = listbox.curselection()
        if selected:
            index = selected[0]
            listbox.delete(index)
            tasks_list.pop(index)
            save_tasks()

    def clear_all():
        tasks_list.clear()
        listbox.delete(0, tk.END)
        save_tasks()

    add_btn = tk.Button(root, text="Add Task", command=add_task,
                        bg="green", fg="black", activebackground="#0a7a0a")
    add_btn.pack(pady=5)

    delete_btn = tk.Button(root, text="Delete Task", command=delete_task,
                           bg="red", fg="black", activebackground="#8b0000")
    delete_btn.pack(pady=5)

    clear_btn = tk.Button(root, text="Clear All", command=clear_all,
                          bg="orange", fg="black", activebackground="#cc8400")
    clear_btn.pack(pady=5)

    load_tasks()

    root.mainloop()

to_do_list()