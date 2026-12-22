import tkinter as tk
from tkinter import ttk
import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).with_name("calculator_history.db")

def init_db():
    with sqlite3.connect(DB_PATH) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            calculation TEXT NOT NULL,
            result TEXT NOT NULL
        )""")

def save_record(calculation, result):
    init_db()
    with sqlite3.connect(DB_PATH) as con:
        con.execute(
            "INSERT INTO history (created_at, calculation, result) VALUES (?, ?, ?)",
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), str(calculation), str(result))
        )

def get_records(limit=200):
    init_db()
    with sqlite3.connect(DB_PATH) as con:
        return con.execute(
            "SELECT created_at, calculation, result FROM history ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()

def clear_records():
    init_db()
    with sqlite3.connect(DB_PATH) as con:
        con.execute("DELETE FROM history")

def create_frame(parent, app):
    frame = ttk.Frame(parent, padding=18)
    ttk.Label(frame, text="Calculation History", font=("Arial", 20, "bold")).pack(anchor="w", pady=(0, 12))
    columns = ("date", "calculation", "result")
    tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)
    for col, title, width in [
        ("date", "Date & Time", 160),
        ("calculation", "Calculation", 260),
        ("result", "Result", 220),
    ]:
        tree.heading(col, text=title)
        tree.column(col, width=width, anchor="w")
    tree.pack(fill="both", expand=True)

    def refresh():
        for item in tree.get_children():
            tree.delete(item)
        for record in get_records():
            tree.insert("", "end", values=record)

    def clear():
        clear_records()
        refresh()

    actions = ttk.Frame(frame)
    actions.pack(fill="x", pady=8)
    ttk.Button(actions, text="Refresh", command=refresh).pack(side="left", padx=3)
    ttk.Button(actions, text="Clear History", command=clear).pack(side="left", padx=3)
    refresh()
    return frame
