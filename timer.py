import tkinter as tk

def timer():
    root = tk.Tk()
    root.title("Timer")
    root.geometry("400x300")

    time_left = 0
    running = False

    def update_label():
        minutes = time_left // 60
        seconds = time_left % 60
        label.config(text=f"{minutes:02}:{seconds:02}")

    def countdown():
        nonlocal time_left, running

        if not running:
            return

        if time_left > 0:
            update_label()
            time_left -= 1
            root.after(1000, countdown)
        else:
            update_label()
            label.config(text="Time's up!")
            running = False

    def start_timer():
        nonlocal time_left, running

        if running:
            return

        try:
            time_left = int(entry.get())
        except ValueError:
            label.config(text="")
            return

        if time_left <= 0:
            label.config(text="Enter a positive number")
            return

        running = True
        countdown()

    def stop_timer():
        nonlocal running, time_left

        running = False
        time_left = 0
        label.config(text="Stopped")

    def reset_timer():
        nonlocal time_left, running

        running = False
        time_left = 0
        entry.delete(0, tk.END)
        label.config(text="00:00")

    entry = tk.Entry(root, font=("Arial", 18))
    entry.pack(pady=20)

    label = tk.Label(root, text="00:00", font=("Arial", 30))
    label.pack(pady=20)

    start_btn = tk.Button(root, text="Start", command=start_timer)
    start_btn.pack(pady=5)

    stop_btn = tk.Button(root, text="Stop", command=stop_timer)
    stop_btn.pack()

    reset_btn = tk.Button(root, text="Reset", command=reset_timer)
    reset_btn.pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    timer()