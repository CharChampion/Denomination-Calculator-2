
import tkinter as tk
from tkinter import messagebox

def calculate():
    denominations = [100, 10, 5, 1]
    amount = int(entry.get())
    if amount <= 0:
        messagebox.showerror("Error Message","Amount entered is less than zero.")
    output.delete("1.0",tk.END)
    for note in denominations:
        count = amount//note
        if count > 0:
            output.insert(tk.END, f"{note}x{count}\n")
        amount = amount%note

window = tk.Tk()
window.geometry("400x400")
window.title("Denomination Calculator")
color = "blue"
window.configure(bg = color)


label = tk.Label(window, text = "Enter the number below", fg = "blue", bg = "yellow")
label.pack(pady = 10)

entry = tk.Entry(window, fg = "blue")
entry.pack(pady = 10)

button = tk.Button(window, text = "Enter", fg = "blue", bg = "yellow", relief = "raised", command = calculate)
button.pack(pady = 10)

output = tk.Text(window, height = 20, width = 20)
output.pack(pady = 10)

window.mainloop()