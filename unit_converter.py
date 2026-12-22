import tkinter as tk
from tkinter import ttk, messagebox

def create_frame(parent, app):
    frame = ttk.Frame(parent, padding=18)
    ttk.Label(frame, text="Unit Converter", font=("Arial", 20, "bold")).pack(anchor="w", pady=(0, 12))
    categories = {
        "Length (KM to Meter)": ("Kilometer", "Meter"),
        "Weight (KG to Gram)": ("Kilogram", "Gram"),
        "Temperature (Celsius to Fahrenheit)": ("Celsius", "Fahrenheit"),
    }
    category = tk.StringVar(value=list(categories)[0])
    amount = tk.StringVar(value="1")
    result = tk.StringVar()
    ttk.Label(frame, text="Conversion").pack(anchor="w")
    ttk.Combobox(frame, textvariable=category, values=list(categories), state="readonly").pack(fill="x", pady=5)
    ttk.Label(frame, text="Value").pack(anchor="w")
    ttk.Entry(frame, textvariable=amount, font=("Arial", 14)).pack(fill="x", pady=5)
    ttk.Label(frame, textvariable=result, font=("Arial", 15)).pack(anchor="w", pady=14)

    def convert():
        try:
            x = float(amount.get())
            if category.get().startswith("Length"):
                answer = x * 1000
                unit = "meter"
            elif category.get().startswith("Weight"):
                answer = x * 1000
                unit = "gram"
            else:
                answer = (x * 9/5) + 32
                unit = "°F"
            result.set(f"Result: {answer:,.4f} {unit}")
            app.add_history("Unit conversion", result.get())
        except Exception as exc:
            messagebox.showerror("Conversion Error", str(exc))

    ttk.Button(frame, text="Convert", command=convert).pack(anchor="w")
    return frame
