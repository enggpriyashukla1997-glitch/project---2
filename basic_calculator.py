import tkinter as tk
from tkinter import ttk, messagebox

def create_frame(parent, app):
    frame = ttk.Frame(parent, padding=18)
    ttk.Label(frame, text="Basic Calculator", font=("Arial", 20, "bold")).pack(anchor="w", pady=(0, 12))
    display = tk.StringVar()
    entry = ttk.Entry(frame, textvariable=display, font=("Arial", 22), justify="right")
    entry.pack(fill="x", pady=8)
    entry.focus_set()

    def press(value):
        display.set(display.get() + str(value))

    def clear():
        display.set("")

    def backspace():
        display.set(display.get()[:-1])

    def calculate():
        expression = display.get().strip()
        if not expression:
            return
        try:
            allowed = set("0123456789+-*/().% ")
            if not set(expression) <= allowed:
                raise ValueError("Only numbers and + - * / % ( ) are allowed.")
            result = eval(expression, {"__builtins__": {}}, {})
            display.set(str(result))
            app.add_history(expression, result)
        except ZeroDivisionError:
            messagebox.showerror("Math Error", "Cannot divide by zero.")
        except Exception as exc:
            messagebox.showerror("Invalid Expression", str(exc))

    buttons = [
        ("7","8","9","/"),
        ("4","5","6","*"),
        ("1","2","3","-"),
        ("0",".","%","+"),
    ]
    grid = ttk.Frame(frame)
    grid.pack(fill="x", pady=8)
    for r, row in enumerate(buttons):
        for c, value in enumerate(row):
            ttk.Button(grid, text=value, command=lambda v=value: press(v)).grid(row=r, column=c, sticky="nsew", padx=3, pady=3, ipadx=8, ipady=10)
    for c in range(4):
        grid.columnconfigure(c, weight=1)
    actions = ttk.Frame(frame)
    actions.pack(fill="x", pady=6)
    ttk.Button(actions, text="Clear", command=clear).pack(side="left", expand=True, fill="x", padx=3)
    ttk.Button(actions, text="Backspace", command=backspace).pack(side="left", expand=True, fill="x", padx=3)
    ttk.Button(actions, text="=", command=calculate).pack(side="left", expand=True, fill="x", padx=3)
    entry.bind("<Return>", lambda event: calculate())
    return frame
