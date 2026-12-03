import tkinter as tk
from tkinter import ttk, messagebox

class AddRecordDialog(tk.Tk):
    """A small dialog for adding one record (name + status)."""
 
    STATUS_OPTIONS = ["Pending", "Confirmed", "Cancelled"]  # constant
 
    def __init__(self):
        super().__init__()          # set up the Tk window first
        self.title("Add Record")
        self.resizable(False, False)       # fixed-size dialog
 
        self.result = None          # will hold the saved record (a dict)
        self._build_widgets()              # build the interface
        self.bind("<Return>", lambda event: self.on_save())  # Enter = Save
        self.bind("<Escape>", lambda event: self.destroy())  # Esc = Cancel
        self.name_entry.focus()            # cursor starts in the Name box
 
    def _build_widgets(self):
        """Create and place every widget. A leading underscore means
        'internal method, not meant to be called from outside'."""
        form = ttk.Frame(self, padding=15)
        form.grid(row=0, column=0)
 
        ttk.Label(form, text="Name:").grid(
            row=0, column=0, sticky="w", pady=5
        )
        self.name_entry = ttk.Entry(form, width=28)
        self.name_entry.grid(row=0, column=1, pady=5)
 
        ttk.Label(form, text="Status:").grid(
            row=1, column=0, sticky="w", pady=5
        )
        self.status_box = ttk.Combobox(
            form, values=self.STATUS_OPTIONS, state="readonly", width=25
        )
        self.status_box.current(0)
        self.status_box.grid(row=1, column=1, pady=5)
 
        self.send_email = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            form, text="Send confirmation", variable=self.send_email
        ).grid(row=2, column=1, sticky="w", pady=5)
 
        buttons = ttk.Frame(form)
        buttons.grid(row=3, column=0, columnspan=2, pady=(15, 0))
        ttk.Button(buttons, text="Save", command=self.on_save).grid(
            row=0, column=0, padx=5
        )
        ttk.Button(buttons, text="Cancel", command=self.destroy).grid(
            row=0, column=1, padx=5
        )
 
    def validate(self):
        """Return an error message (str) if invalid, else None."""
        if not self.name_entry.get().strip():
            return "Please enter a name before saving."
        return None
 
    def on_save(self):
        """Callback for the Save button."""
        error = self.validate()
        if error:
            messagebox.showwarning("Cannot save", error)
            self.name_entry.focus()
            return
        self.result = {
            "name": self.name_entry.get().strip(),
            "status": self.status_box.get(),
            "send_email": self.send_email.get(),
        }
        name = self.result["name"]
        messagebox.showinfo("Saved", f"Record for {name} saved.")
        self.destroy()                     # close the dialog
        
        
        
app = AddRecordDialog()
app.mainloop()
print("Dialog returned:", app.result)

