import tkinter as tk
from tkinter import ttk
import basic_calculator
import scientific
import age_calculator
import emi_finance
import unit_converter
import graph_calculator
import history

class MasterSmartCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Master Smart Calculator")
        self.geometry("1050x680")
        self.minsize(850, 560)
        self.configure(bg="#f3f5f8")
        history.init_db()

        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Title.TLabel", font=("Arial", 22, "bold"))
        style.configure("Nav.TButton", font=("Arial", 10, "bold"), padding=9)

        header = ttk.Frame(self, padding=(18, 14))
        header.pack(fill="x")
        ttk.Label(header, text="MASTER SMART CALCULATOR", style="Title.TLabel").pack(side="left")
        ttk.Label(header, text="Professional Python Project", foreground="gray").pack(side="right")

        body = ttk.Frame(self)
        body.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        self.sidebar = ttk.Frame(body, padding=10)
        self.sidebar.pack(side="left", fill="y")
        self.content = ttk.Frame(body, padding=12)
        self.content.pack(side="left", fill="both", expand=True)

        ttk.Label(self.sidebar, text="DASHBOARD", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 10))
        self.pages = {
            "Home": None,
            "Basic Calculator": basic_calculator,
            "Scientific Calculator": scientific,
            "Age Calculator": age_calculator,
            "EMI & Finance": emi_finance,
            "Unit Converter": unit_converter,
            "Graph Calculator": graph_calculator,
            "Calculation History": history,
        }
        for name in self.pages:
            ttk.Button(self.sidebar, text=name, style="Nav.TButton",
                       command=lambda n=name: self.show_page(n)).pack(fill="x", pady=3)

        self.show_page("Home")

    def add_history(self, calculation, result):
        history.save_record(calculation, result)

    def show_page(self, name):
        for child in self.content.winfo_children():
            child.destroy()
        if name == "Home":
            home = ttk.Frame(self.content, padding=22)
            home.pack(fill="both", expand=True)
            ttk.Label(home, text="Welcome to Master Smart Calculator", font=("Arial", 22, "bold")).pack(anchor="w", pady=(10, 8))
            ttk.Label(home, text="Choose a calculator from the left navigation menu.", font=("Arial", 12)).pack(anchor="w")
            cards = ttk.Frame(home)
            cards.pack(fill="x", pady=28)
            descriptions = [
                ("Basic", "Addition, subtraction, multiplication and division"),
                ("Scientific", "Trigonometry, logarithms, powers and factorial"),
                ("Age", "Calculate age in years, months and days"),
                ("Finance", "Monthly EMI, interest and total payment"),
                ("Converter", "Length, weight and temperature conversion"),
                ("Graph", "Plot mathematical functions"),
                ("History", "Saved calculations using SQLite database"),
            ]
            for i, (title, desc) in enumerate(descriptions):
                card = ttk.LabelFrame(cards, text=title, padding=12)
                card.grid(row=i//2, column=i%2, sticky="nsew", padx=6, pady=6)
                ttk.Label(card, text=desc, wraplength=290).pack(anchor="w")
            cards.columnconfigure(0, weight=1)
            cards.columnconfigure(1, weight=1)
        else:
            page = self.pages[name].create_frame(self.content, self)
            page.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = MasterSmartCalculator()
    app.mainloop()
