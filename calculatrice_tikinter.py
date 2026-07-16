import tkinter as tk


def click(value):
    entry.insert(tk.END, value)


def clear():
    entry.delete(0, tk.END)


def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except ZeroDivisionError:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error: Div by 0")
    except (SyntaxError, NameError):
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error: Invalid input")


root = tk.Tk()
root.title("calculatrice youssef")

entry = tk.Entry(root, width=20, font=("Arial", 18))
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row, col = 1, 0
for b in buttons:
    if b == '=':
        cmd = calculate
    else:
        def cmd(x=b): return click(x)
    tk.Button(root, text=b, width=5, height=2,
              command=cmd).grid(row=row, column=col)
    col += 1
    if col > 3:
        col = 0
        row += 1

tk.Button(root, text="C", width=23, height=2, command=clear).grid(
    row=row, column=0, columnspan=4)

root.mainloop()
