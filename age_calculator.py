import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

def create_frame(parent, app):
    frame = ttk.Frame(parent, padding=18)
    ttk.Label(frame, text="Age Calculator", font=("Arial", 20, "bold")).pack(anchor="w", pady=(0, 12))
    ttk.Label(frame, text="Date of Birth (YYYY-MM-DD)").pack(anchor="w")
    dob = tk.StringVar()
    ttk.Entry(frame, textvariable=dob, font=("Arial", 14)).pack(fill="x", pady=6)
    result = tk.StringVar()
    ttk.Label(frame, textvariable=result, font=("Arial", 14), wraplength=650).pack(anchor="w", pady=18)

    def calculate():
        try:
            birth = date.fromisoformat(dob.get().strip())
            today = date.today()
            if birth > today:
                raise ValueError("Birth date cannot be in the future.")
            years = today.year - birth.year
            months = today.month - birth.month
            days = today.day - birth.day
            if days < 0:
                from calendar import monthrange
                prev_month = today.month - 1 or 12
                prev_year = today.year if today.month > 1 else today.year - 1
                days += monthrange(prev_year, prev_month)[1]
                months -= 1
            if months < 0:
                months += 12
                years -= 1
            total_days = (today - birth).days
            result.set(f"Your age is {years} years, {months} months and {days} days.\nTotal days lived: {total_days}")
            app.add_history("Age calculation", f"{years}y {months}m {days}d")
        except Exception as exc:
            messagebox.showerror("Invalid Date", f"Please enter date as YYYY-MM-DD.\n{exc}")

    ttk.Button(frame, text="Calculate Age", command=calculate).pack(anchor="w")
    ttk.Label(frame, text="Example: 1997-05-21", foreground="gray").pack(anchor="w", pady=8)
    return frame
