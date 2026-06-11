import tkinter as tk
from tkinter import messagebox

# Create main window
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("300x400")
window.resizable(False, False)

# Entry field to show numbers
entry = tk.Entry(window, font=("Arial", 20), justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

# Global variable to store current number and operation
current_number = ""
operation = None
first_number = None

# Function to add number to display
def add_number(num):
    global current_number
    current_number += str(num)
    entry.delete(0, tk.END)
    entry.insert(0, current_number)

# Function to clear everything
def clear():
    global current_number, first_number, operation
    current_number = ""
    first_number = None
    operation = None
    entry.delete(0, tk.END)

# Function to set operation
def set_operation(op):
    global first_number, operation, current_number
    if current_number:
        first_number = float(current_number)
        operation = op
        current_number = ""

# Function to calculate result
def calculate():
    global current_number, first_number, operation
    if current_number and first_number is not None and operation:
        second_number = float(current_number)
        
        if operation == "+":
            result = first_number + second_number
        elif operation == "-":
            result = first_number - second_number
        elif operation == "*":
            result = first_number * second_number
        elif operation == "/":
            if second_number != 0:
                result = first_number / second_number
            else:
                messagebox.showerror("Error", "Cannot divide by zero!")
                clear()
                return
        elif operation == "^":
            result = first_number ** second_number
        elif operation == "%":
            result = first_number % second_number
        
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
        current_number = str(result)
        first_number = None
        operation = None

# Create buttons
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("C", 4, 2), ("+", 4, 3),
    ("^", 5, 0), ("%", 5, 1), ("=", 5, 2)
]

for text, row, col in buttons:
    if text == "=":
        btn = tk.Button(window, text=text, font=("Arial", 14), command=calculate)
    elif text == "C":
        btn = tk.Button(window, text=text, font=("Arial", 14), command=clear)
    elif text in ["+", "-", "*", "/", "^", "%"]:
        btn = tk.Button(window, text=text, font=("Arial", 14), command=lambda op=text: set_operation(op))
    else:
        btn = tk.Button(window, text=text, font=("Arial", 14), command=lambda n=text: add_number(n))
    
    btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

# Make buttons expand
for i in range(6):
    window.grid_rowconfigure(i, weight=1)
for i in range(4):
    window.grid_columnconfigure(i, weight=1)

# Run the calculator
window.mainloop()