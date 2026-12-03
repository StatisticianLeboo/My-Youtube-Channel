import tkinter as tk
from tkinter import ttk
 
root = tk.Tk()
table = ttk.Treeview(root, columns=("name", "status", "date_added"), show="headings")
table.heading("name", text="Name")
table.heading("status", text="Status")
table.heading("date_added", text="Date Added")
 
table.insert("", "end", iid="1", values=("Amina", "Pending", "2023-10-01"))
table.insert("", "end", iid="2", values=("John", "Confirmed", "2023-10-02"))
table.insert("", "end", iid="3", values=("Liam", "Cancelled", "2023-10-03"))
table.pack(padx=10, pady=10)
 
def show_selected():
    selected = table.selection()        # a tuple of item ids, e.g. ("2",)
    if selected:
        print(selected[3], table.item(selected[3], "values"))
 
ttk.Button(root, text="Show selected", command=show_selected).pack(pady=(0, 10))
root.mainloop()
