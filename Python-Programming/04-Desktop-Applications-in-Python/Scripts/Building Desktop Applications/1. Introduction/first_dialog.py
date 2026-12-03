import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("First Dialog")
root.geometry("400x200")

label = ttk.Label(root, text="Nobody has clicked yet!")
label.pack(pady=20)

def on_click():
    label.config(text="Button has been clicked!")


button = ttk.Button(root, text="Click Me!", command=on_click)
button.pack(pady=10)

root.mainloop()