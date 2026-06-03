
import tkinter as tk
from tkinter import messagebox

# Function to check palindrome
def check_palindrome():
    text = entry.get()
    cleaned = text.replace(" ", "").lower()  # ignore spaces & case
    if cleaned == cleaned[::-1]:
        messagebox.showinfo("Result", f"'{text}' is a Palindrome")
    else:
        messagebox.showinfo("Result", f"'{text}' is NOT a Palindrome")

# Create main window
root = tk.Tk()
root.title("Palindrome Checker")
root.geometry("350x200")

# Heading Label
label = tk.Label(root, text="Palindrome Checker", font=("Arial", 16))
label.pack(pady=10)

# Input field
entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=10)

# Button to check palindrome
btn = tk.Button(root, text="Check", font=("Arial", 12), command=check_palindrome)
btn.pack(pady=10)

# Run the application
root.mainloop()

