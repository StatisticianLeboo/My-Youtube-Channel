import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Add Record")
root.geometry("380x240")
 
form = ttk.Frame(root, padding=15)
form.grid(row=0, column=0)
 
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
status_box.current(0)
status_box.grid(row=1, column=1, pady=5)
 
def save():
    name = name_entry.get().strip()    # .strip() removes stray spaces
    if not name:                              # empty string is "falsy"
        messagebox.showwarning(
            "Missing name", "Please enter a name before saving."
        )
        name_entry.focus()                # cursor back in the box
        return                                # stop here, do not save
    record = {"name": name, "status": status_box.get()}
    print("Saved:", record)            # later: save to a database
    messagebox.showinfo("Saved", f"Record for {name} saved.")
 
ttk.Button(form, text="Save", command=save).grid(row=2, column=0, pady=15)
ttk.Button(form, text="Cancel", command=root.destroy).grid(
    row=2, column=1, sticky="w"
)
 
root.mainloop()
