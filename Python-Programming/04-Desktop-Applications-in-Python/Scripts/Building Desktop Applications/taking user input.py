import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Greeting")
root.geometry("400x220")
 
ttk.Label(root, text="Enter your name:").pack(pady=(20, 5))
 
name_entry = ttk.Entry(root, width=30)     # a one-line text box
name_entry.pack()
 
result = ttk.Label(root, text="")
result.pack(pady=15)
 
def greet():
    name = name_entry.get()         # .get() reads the text (a string)
    result.config(text=f"Hello, {name}!")
 
ttk.Button(root, text="Greet", command=greet).pack()
 
root.mainloop()