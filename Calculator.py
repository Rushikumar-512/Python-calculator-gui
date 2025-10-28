import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("320x420")
root.resizable(False, False)
root.config(bg="#0f172a")

# Entry field
expression = ""

def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def clear():
    global expression
    expression = ""
    equation.set("")

def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)

def equalpress():
    try:
        global expression
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero")
        expression = ""
        equation.set("")
    except:
        messagebox.showerror("Error", "Invalid Input")
        expression = ""
        equation.set("")

equation = tk.StringVar()

entry_frame = tk.Frame(root, bg="#0f172a")
entry_frame.pack(pady=10)
entry_field = tk.Entry(entry_frame, textvariable=equation, font=('consolas', 20), bd=5, insertwidth=4,
                       width=16, borderwidth=4, relief='ridge', justify='right', bg="#1e293b", fg="white")
entry_field.grid(row=0, column=0)

# Button layout
btn_frame = tk.Frame(root, bg="#0f172a")
btn_frame.pack()

buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '=', '+')
]

for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        if char == "=":
            btn = tk.Button(btn_frame, text=char, padx=20, pady=20, bg="#16a34a", fg="white",
                            font=('consolas', 14), relief='ridge', command=equalpress)
        else:
            btn = tk.Button(btn_frame, text=char, padx=20, pady=20, bg="#1e293b", fg="white",
                            font=('consolas', 14), relief='ridge', command=lambda ch=char: press(ch))
        btn.grid(row=r, column=c, padx=5, pady=5)

# Clear and Backspace buttons
control_frame = tk.Frame(root, bg="#0f172a")
control_frame.pack(pady=10)

tk.Button(control_frame, text='Clear', padx=25, pady=10, bg="#dc2626", fg="white",
          font=('consolas', 12), relief='ridge', command=clear).grid(row=0, column=0, padx=10)

tk.Button(control_frame, text='Back', padx=25, pady=10, bg="#2563eb", fg="white",
          font=('consolas', 12), relief='ridge', command=backspace).grid(row=0, column=1, padx=10)

root.mainloop()
