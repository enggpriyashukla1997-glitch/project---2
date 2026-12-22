import tkinter as tk
from tkinter import ttk, messagebox
import math

def create_frame(parent, app):
    frame = ttk.Frame(parent, padding=18)
    ttk.Label(frame, text="Scientific Calculator", font=("Arial", 20, "bold")).pack(anchor="w", pady=(0, 12))
    expression = tk.StringVar()
    ttk.Entry(frame, textvariable=expression, font=("Arial", 20), justify="right").pack(fill="x", pady=8)

    def add(text):
        expression.set(expression.get() + text)

    def calculate():
        try:
            text = expression.get().replace("^", "**")
            safe = {name: getattr(math, name) for name in dir(math) if not name.startswith("_")}
            safe.update({"abs": abs, "round": round})
            result = eval(text, {"__builtins__": {}}, safe)
            expression.set(str(result))
            app.add_history(text, result)
        except Exception as exc:
            messagebox.showerror("Calculation Error", str(exc))

    keys = [
        ["7","8","9","/","sqrt("],
        ["4","5","6","*","^"],
        ["1","2","3","-","pi"],
        ["0",".","(",")","+"],
        ["sin(","cos(","tan(","log10(","ln("],
        ["asin(","acos(","atan(","exp(","!"],
    ]
    panel = ttk.Frame(frame)
    panel.pack(fill="x", pady=8)
    for r, row in enumerate(keys):
        for c, key in enumerate(row):
            def command(k=key):
                if k == "!":
                    try:
                        n = int(float(expression.get()))
                        expression.set(str(math.factorial(n)))
                    except Exception:
                        messagebox.showerror("Factorial", "Factorial requires a non-negative integer.")
                elif k == "pi":
                    add("pi")
                elif k == "ln(":
                    add("log(")
                else:
                    add(k)
            ttk.Button(panel, text=key, command=command).grid(row=r, column=c, sticky="nsew", padx=2, pady=2, ipady=7)
    for c in range(5):
        panel.columnconfigure(c, weight=1)
    ttk.Button(frame, text="Calculate", command=calculate).pack(fill="x", pady=5)
    ttk.Button(frame, text="Clear", command=lambda: expression.set("")).pack(fill="x")
    ttk.Label(frame, text="Angles are in radians. Use parentheses, e.g. sin(pi/2).", foreground="gray").pack(anchor="w", pady=8)
    return frame
