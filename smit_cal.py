


import tkinter as tk

# Main window
root = tk.Tk()
root.title("Basic Calculator")
root.geometry("300x400")

# Entry box for display
entry = tk.Entry(root, width=16, font=("Arial", 24), borderwidth=2, relief="solid")
entry.grid(row=0, column=0, columnspan=4, pady=10)

# Function to add text to entry box
def button_click(value):
    entry.insert(tk.END, value)

# Function to clear screen
def clear():
    entry.delete(0, tk.END)

# Function to evaluate the expression
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Handle keyboard key press
def key_handler(event):
    key = event.char
    if key in "0123456789+-*/.":
        button_click(key)
    elif event.keysym == "Return":  # Enter key
        calculate()
    elif event.keysym == "BackSpace":
        entry.delete(len(entry.get())-1, tk.END)

# Bind keyboard input to window
root.bind("<Key>", key_handler)

# Button layout
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3)
]

# Create buttons
for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, width=5, height=2,
                        command=calculate, bg="#90EE90")
    else:
        btn = tk.Button(root, text=text, width=5, height=2,
                        command=lambda t=text: button_click(t))
    btn.grid(row=row, column=col, padx=5, pady=5)

# Clear button
clear_btn = tk.Button(root, text="Clear", width=22, height=2, command=clear, bg="#FF7F7F")
clear_btn.grid(row=5, column=0, columnspan=4, pady=10)

root.mainloop()

