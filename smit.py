import tkinter as tk
from tkinter import messagebox

def convert_temp():
    try:
        temp = float(entry.get())
        if var.get() == 1:   # Celsius to Fahrenheit
            result = (temp * 9/5) + 32
            output_label.config(text=f"{temp}°C = {result:.2f}°F")
        else:   # Fahrenheit to Celsius
            result = (temp - 32) * 5/9
            output_label.config(text=f"{temp}°F = {result:.2f}°C")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number")

root = tk.Tk()
root.title("Temperature Converter")
root.geometry("350x250")

var = tk.IntVar(value=1)

title = tk.Label(root, text="Temperature Converter", font=("Arial", 14, "bold"))
title.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack()

radio1 = tk.Radiobutton(root, text="Celsius to Fahrenheit", variable=var, value=1)
radio1.pack()
radio2 = tk.Radiobutton(root, text="Fahrenheit to Celsius", variable=var, value=2)
radio2.pack()

btn = tk.Button(root, text="Convert", command=convert_temp, font=("Arial", 12))
btn.pack(pady=10)

output_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
output_label.pack()

root.mainloop()
0