import tkinter as tk
from tkinter import messagebox
import numpy as np
import pandas as pd

# ---------- Functions ----------

def get_data():
    try:
        data = list(map(float, entry.get().split(",")))
        if not data:
            raise ValueError
        return np.array(data)
    except:
        messagebox.showerror(
            "Invalid Input",
            "Enter numbers separated by commas\nExample: 10,20,30"
        )
        return None


def calculate_mean():
    data = get_data()
    if data is not None:
        result.set(f"Mean = {np.mean(data):.2f}")


def calculate_median():
    data = get_data()
    if data is not None:
        result.set(f"Median = {np.median(data):.2f}")


def calculate_mode():
    data = get_data()
    if data is not None:
        mode = pd.Series(data).mode().tolist()
        result.set(f"Mode = {mode}")


def calculate_std():
    data = get_data()
    if data is not None:
        result.set(f"Std Dev = {np.std(data):.2f}")


def calculate_variance():
    data = get_data()
    if data is not None:
        result.set(f"Variance = {np.var(data):.2f}")


def clear():
    entry.delete(0, tk.END)
    result.set("")

# ---------- GUI ----------

root = tk.Tk()
root.title("Data Science Calculator")
root.geometry("420x400")
root.resizable(False, False)

title = tk.Label(
    root, text="📊 Data Science Calculator",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

entry = tk.Entry(
    root, font=("Arial", 14),
    justify="center"
)
entry.pack(fill=tk.X, padx=20, pady=10)

hint = tk.Label(
    root,
    text="Enter numbers separated by commas\nExample: 10,20,30",
    font=("Arial", 10)
)
hint.pack()

result = tk.StringVar()
result_label = tk.Label(
    root,
    textvariable=result,
    font=("Arial", 14),
    fg="blue"
)
result_label.pack(pady=15)

btn_frame = tk.Frame(root)
btn_frame.pack()

tk.Button(btn_frame, text="Mean", width=12, command=calculate_mean).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Median", width=12, command=calculate_median).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Mode", width=12, command=calculate_mode).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Std Dev", width=12, command=calculate_std).grid(row=1, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Variance", width=12, command=calculate_variance).grid(row=2, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Clear", width=12, command=clear).grid(row=2, column=1, padx=5, pady=5)

root.mainloop()
