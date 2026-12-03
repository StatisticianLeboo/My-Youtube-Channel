"""
CHAPTER 5 — FROM WIREFRAME TO CODE: THE LOGIN DIALOG
=====================================================================
This builds the login screen sketched as a Lo-Fi wireframe in Chapter 3:
a logo area, Username and Password fields stacked together, ONE big
LOG IN button (the primary action) and a small, quiet "Forgot password?"
link (a secondary action).

Run it:   python login_dialog_tkinter.py
"""
import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Student Results System - Login")
root.resizable(False, False)

# Styles let us control size and weight (visual hierarchy from Chapter 2)
style = ttk.Style()
style.configure("Primary.TButton", font=("Segoe UI", 12, "bold"), padding=8)
style.configure(
    "Link.TLabel", foreground="#1F4E79", font=("Segoe UI", 9, "underline")
)

form = ttk.Frame(root, padding=25)
form.grid(row=0, column=0)

ttk.Label(form, text="Institution Name", font=("Segoe UI", 14, "bold")).grid(
    row=0, column=0, pady=(0, 15)
)

ttk.Label(form, text="Username").grid(row=1, column=0, sticky="w")
username = ttk.Entry(form, width=30)
username.grid(row=2, column=0, pady=(0, 10))

ttk.Label(form, text="Password").grid(row=3, column=0, sticky="w")
password = ttk.Entry(form, width=30, show="*")   # show="*" hides typing
password.grid(row=4, column=0, pady=(0, 15))


def log_in():
    """Callback for the LOG IN button."""
    if not username.get().strip() or not password.get():
        messagebox.showwarning(
            "Missing details", "Please enter your username and password."
        )
        return
    # A real app would now check the details against the database.
    messagebox.showinfo("Login", f"Logging in {username.get().strip()}...")


ttk.Button(form, text="LOG IN", style="Primary.TButton", command=log_in).grid(
    row=5, column=0, sticky="ew"
)
ttk.Label(form, text="Forgot password?", style="Link.TLabel").grid(
    row=6, column=0, pady=(10, 0)
)

username.focus()          # cursor starts in the Username box
root.mainloop()
