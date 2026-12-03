import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Greeting")
root.geometry("400x200")

form = ttk.Frame(root, padding=15)
form.grid(row = 0, column =0, sticky = "nsew")

ttk.Label(form, text="Name:").grid(row=0, column=0, sticky="w", pady=5)
name_entry = ttk.Entry(form, width=28)
name_entry.grid(row=0, column=1, pady=5)

ttk.Label(form, text="Status:").grid(row=1, column=0, sticky="w", pady=5)
status_box = ttk.Combobox(
    form,
    values=["Pending", "Confirmed", "Cancelled"],
    state="readonly",
    width=25,
)
status_box.current(1)
status_box.grid(row=1, column=1, pady=5)

send_email = tk.BooleanVar(value=True)
ttk.Checkbutton(form, text="Send Email Notification", variable=send_email).grid(row=2, column=1, sticky="w", pady=5)

ttk.Button(form, text="Save").grid(row = 3, column = 0, pady=5)
ttk.Button(form, text="Cancel", command=root.destroy).grid(row=3, column=1, sticky="w")

root.mainloop()

