import tkinter as tk
from tkinter import ttk, messagebox

def create_frame(parent, app):
    frame = ttk.Frame(parent, padding=18)
    ttk.Label(frame, text="EMI & Finance Calculator", font=("Arial", 20, "bold")).pack(anchor="w", pady=(0, 12))
    values = {}
    for label, key, default in [
        ("Loan Amount (₹)", "principal", "500000"),
        ("Annual Interest Rate (%)", "rate", "10"),
        ("Loan Tenure (Years)", "years", "5"),
    ]:
        ttk.Label(frame, text=label).pack(anchor="w")
        values[key] = tk.StringVar(value=default)
        ttk.Entry(frame, textvariable=values[key], font=("Arial", 13)).pack(fill="x", pady=(2, 8))
    output = tk.StringVar()
    ttk.Label(frame, textvariable=output, font=("Arial", 14), justify="left").pack(anchor="w", pady=14)

    def calculate():
        try:
            p = float(values["principal"].get())
            annual = float(values["rate"].get())
            years = float(values["years"].get())
            if p <= 0 or annual < 0 or years <= 0:
                raise ValueError("Amount and tenure must be positive; rate cannot be negative.")
            n = round(years * 12)
            r = annual / 12 / 100
            emi = p / n if r == 0 else p * r * (1+r)**n / ((1+r)**n - 1)
            total = emi * n
            interest = total - p
            output.set(f"Monthly EMI: ₹{emi:,.2f}\nTotal Interest: ₹{interest:,.2f}\nTotal Payment: ₹{total:,.2f}")
            app.add_history("EMI calculation", f"EMI ₹{emi:,.2f}")
        except Exception as exc:
            messagebox.showerror("Input Error", str(exc))

    ttk.Button(frame, text="Calculate EMI", command=calculate).pack(anchor="w")
    return frame
