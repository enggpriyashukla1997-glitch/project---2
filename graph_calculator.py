import tkinter as tk
from tkinter import ttk, messagebox

def create_frame(parent, app):
    frame = ttk.Frame(parent, padding=18)
    ttk.Label(frame, text="Graph Calculator", font=("Arial", 20, "bold")).pack(anchor="w", pady=(0, 8))
    ttk.Label(frame, text="Enter a function of x, for example: x**2, sin(x), 2*x+1").pack(anchor="w")
    expression = tk.StringVar(value="x**2")
    ttk.Entry(frame, textvariable=expression, font=("Arial", 14)).pack(fill="x", pady=6)
    plot_area = ttk.Frame(frame)
    plot_area.pack(fill="both", expand=True)

    def plot():
        try:
            import numpy as np
            from matplotlib.figure import Figure
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
            import math
            for child in plot_area.winfo_children():
                child.destroy()
            x = np.linspace(-10, 10, 400)
            safe = {name: getattr(np, name) for name in dir(np) if not name.startswith("_")}
            safe.update({"x": x, "pi": np.pi, "e": np.e})
            y = eval(expression.get().replace("^", "**"), {"__builtins__": {}}, safe)
            if np.isscalar(y):
                y = np.full_like(x, y)
            fig = Figure(figsize=(7, 4), dpi=100)
            ax = fig.add_subplot(111)
            ax.plot(x, y)
            ax.axhline(0, linewidth=0.8)
            ax.axvline(0, linewidth=0.8)
            ax.grid(True)
            ax.set_title(f"y = {expression.get()}")
            canvas = FigureCanvasTkAgg(fig, master=plot_area)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
            app.add_history("Graph", expression.get())
        except ImportError:
            messagebox.showerror("Missing Package", "Install graph packages using: pip install matplotlib numpy")
        except Exception as exc:
            messagebox.showerror("Graph Error", str(exc))

    ttk.Button(frame, text="Draw Graph", command=plot).pack(anchor="w", pady=6)
    ttk.Label(frame, text="Graph feature requires matplotlib and numpy.", foreground="gray").pack(anchor="w")
    return frame
