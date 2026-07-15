import tkinter as tk
import ast
import operator
import math

ops = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}


def safe_eval(node):
    if isinstance(node, ast.Expression):
        return safe_eval(node.body)

    if isinstance(node, ast.Constant):
        return node.value

    if isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.USub):
            return -safe_eval(node.operand)
        if isinstance(node.op, ast.UAdd):
            return safe_eval(node.operand)

    if isinstance(node, ast.BinOp):
        left = safe_eval(node.left)
        right = safe_eval(node.right)

        op = type(node.op)

        if op not in ops:
            raise ValueError("Unsupported operator")

        return ops[op](left, right)

    raise ValueError("Invalid expression")


def start_calculator():
    root = tk.Tk()
    root.title("Calculator")
    root.geometry("300x450")
    root.configure(bg="#1e1e1e")

    entry = tk.Entry(
        root,
        font=("Arial", 20),
        justify="right",
        bg="#2a2a2a",
        fg="white",
        insertbackground="white"
    )
    entry.grid(row=0, column=0, columnspan=4, sticky="nsew")

    result_label = tk.Label(
        root,
        text="Result",
        font=("Arial", 14),
        bg="#1e1e1e",
        fg="white"
    )
    result_label.grid(row=1, column=0, columnspan=4)

    history = []

    history_label = tk.Label(
        root,
        text="",
        font=("Arial", 10),
        bg="#1e1e1e",
        fg="gray",
        justify="left",
        anchor="w"
    )
    history_label.grid(row=8, column=0, columnspan=4, sticky="nsew")

    def add(symbol):
        current = entry.get()
        operators = "+-*/%"

        if current and current[-1] in operators and symbol in operators:
            return

        entry.insert(tk.END, symbol)

    def clear():
        entry.delete(0, tk.END)
        result_label.config(text="Result")

    def backspace():
        current = entry.get()
        entry.delete(0, tk.END)
        entry.insert(0, current[:-1])

    def toggle_sign():
        value = entry.get()

        if not value:
            return

        if value.startswith("-"):
            entry.delete(0, tk.END)
            entry.insert(0, value[1:])
        else:
            entry.delete(0, tk.END)
            entry.insert(0, "-" + value)

    def square_root():
        try:
            value =float(entry.get())
            result = math.sqrt(value)
            result_label.config(text=f"= {result}")

            history.append(f"√{value} = {result}")
            history_label.config(text="\n".join(history[-5:]))
        except:
            result_label.config(text="Error")


    def calculate():
        try:
            expr = entry.get()

            if not expr:
                result_label.config(text="Error")
                return

            if expr[-1] in "+-*/%":
                result_label.config(text="Error")
                return

            if expr.endswith("%"):
                expr = expr[:-1] + "/100"

            tree = ast.parse(expr, mode="eval")
            result = safe_eval(tree)

            result_label.config(text=f"= {result}")

            history.append(f"{expr} = {result}")
            history_label.config(text="\n".join(history[-5:]))

        except ZeroDivisionError:
            result_label.config(text="Cannot divide by 0")

        except Exception:
            result_label.config(text="Error")

    buttons = [
        ("C", 2, 0), ("+/-", 2, 1), ("%", 2, 2), ("/", 2, 3),
        ("7", 3, 0), ("8", 3, 1), ("9", 3, 2), ("*", 3, 3),
        ("4", 4, 0), ("5", 4, 1), ("6", 4, 2), ("-", 4, 3),
        ("1", 5, 0), ("2", 5, 1), ("3", 5, 2), ("+", 5, 3),
        ("⌫", 6, 0), ("0", 6, 1), (".", 6, 2), ("**", 6, 3),
        ("(", 7, 0), (")", 7, 1), ("=", 7, 2),  ("√", 7, 3)
    ]

    for text, row, col in buttons:

        if text == "=":
            cmd = calculate
            color = "#3a7bd5"

        elif text == "C":
            cmd = clear
            color = "#c0392b"

        elif text == "⌫":
            cmd = backspace
            color = "#333333"

        elif text == "+/-":
            cmd = toggle_sign
            color = "#444444"

        elif text in "+-*/%":
            cmd = lambda t=text: add(t)
            color = "#e67e22"

        elif text == "**":
            cmd = lambda t=text: add(t)
            color = "#e67e22"

        elif text == "√":
            cmd = square_root
            color = "#e67e22"

        else:
            cmd = lambda t=text: add(t)
            color = "#3a3a3a"

        tk.Button(
            root,
            text=text,
            font=("Arial", 14),
            command=cmd,
            bg=color,
            fg="white",
            highlightbackground=color
        ).grid(row=row, column=col, sticky="nsew")

    for i in range(8):
        root.grid_rowconfigure(i, weight=1)

    for i in range(4):
        root.grid_columnconfigure(i, weight=1)

    root.mainloop()


if __name__ == "__main__":
    start_calculator()