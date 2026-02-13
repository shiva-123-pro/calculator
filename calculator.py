import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("350x450")
root.resizable(False, False)

# Global expression variable
expression = ""

# Function to update expression
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

# Function to evaluate expression
def equalpress():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except:
        equation.set("Error")
        expression = ""

# Function to clear screen
def clear():
    global expression
    expression = ""
    equation.set("")

# StringVar for display
equation = tk.StringVar()

# Entry field
entry = tk.Entry(root, textvariable=equation, font=('Arial', 20), bd=10, relief="ridge", justify='right')
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20)

# Button styling
btn_params = {'font': ('Arial', 18), 'bd': 5, 'relief': 'ridge', 'width': 5, 'height': 2}

# Number Buttons
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
]

for (text, row, col) in buttons:
    if text == "C":
        tk.Button(root, text=text, command=clear, **btn_params).grid(row=row, column=col)
    else:
        tk.Button(root, text=text, command=lambda t=text: press(t), **btn_params).grid(row=row, column=col)

# Equal button
tk.Button(root, text="=", command=equalpress, font=('Arial', 18), bd=5, relief="ridge",
          width=22, height=2).grid(row=5, column=0, columnspan=4)

root.mainloop()
