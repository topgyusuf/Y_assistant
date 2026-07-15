import tkinter as tk
from idlelib import window
from tkinter import messagebox


def notes():
    root = tk.Tk()
    root.title("Notes")
    root.geometry("500x450")

    text = tk.Text(root, width=40, height=10)
    text.pack(pady=10)

    def save_note():
        note = text.get("1.0", "end-1c")

        if note.strip() == "":
            return

        with open("notes.txt", "a", encoding="utf-8") as file:
            file.write(note.strip() + "\n")

        text.delete("1.0", "end")
        messagebox.showinfo("Saved", "Note saved successfully!")

    def show_note():
        window = tk.Toplevel()
        window.title("Saved Notes")
        window.geometry("400x300")

        list_box = tk.Listbox(window, width=50, height=15)
        list_box.pack(pady=10)

        try:
            with open("notes.txt", "r", encoding="utf-8") as file:
                lines = file.readlines()

            if not lines:
                list_box.insert(tk.END, "No notes yet")
            else:
                for line in lines:
                    list_box.insert(tk.END, line.strip())

        except FileNotFoundError:
            list_box.insert(tk.END, "No notes file found")

    def delete_note():
        
        confirm = messagebox.askyesno("Delete All", "Are you sure you want to delete all saved notes?")
        if confirm:
            try:
                with open("notes.txt", "w", encoding="utf-8") as file:
                    file.write("")
                messagebox.showinfo("Success", "All notes have been deleted.")
            except Exception as e:
                messagebox.showerror("Error", f"Could not delete notes: {e}")

    def delete_one():
        selected = list_box.curselection()
        if selected:
            index(selected[0])
            list_box.delete(index)
            list_box.pop(index)
            list_box()


    def exit_app():
        root.destroy()

    exit_btn = tk.Button(root, text="Exit", command=exit_app, width=15)
    exit_btn.pack(pady=5)

    save_btn = tk.Button(root, text="Save Note", command=save_note, width=15)
    save_btn.pack(pady=5)

    show_btn = tk.Button(root, text="Show All Notes", command=show_note, width=15)
    show_btn.pack(pady=5)

    delete_btn = tk.Button(root, text="Clear All Notes", command=delete_note, width=15, fg="red")
    delete_btn.pack(pady=5)

    delete_one = tk.Button(window, text="Delete Note", command=delete_one, width=15)

    root.mainloop()


if __name__ == "__main__":
    notes()