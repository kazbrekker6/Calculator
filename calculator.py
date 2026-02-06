import tkinter as tk

def press(key):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(key))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry field
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, ipadx=8, ipady=15, padx=10, pady=10)

# Button frame
frame = tk.Frame(root)
frame.pack()

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 0
col = 0

for button in buttons:
    if button == "=":
        btn = tk.Button(frame, text=button, width=5, height=2,
                        font=("Arial", 15), command=calculate)
    else:
        btn = tk.Button(frame, text=button, width=5, height=2,
                        font=("Arial", 15), command=lambda b=button: press(b))

    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1

    if col == 4:
        col = 0
        row += 1

# Clear button
clear_btn = tk.Button(root, text="C", font=("Arial", 15),
                      command=clear, bg="red", fg="white")
clear_btn.pack(fill=tk.BOTH, padx=10, pady=10)

root.mainloop()
