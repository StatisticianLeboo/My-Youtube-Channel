"""
CHAPTER 6 - A COMPLETE RECORDS APPLICATION (Tkinter + MVC)
=====================================================================
Companion file for Chapter 6 (Desktop Application Unit 0613 551 18A).

This is a small but COMPLETE desktop application. It shows a table of
records and lets the user Add, Edit, Delete and Search them. The data is
saved in a file (records.json) so it is still there next time you open
the program.

It is organised with the MVC pattern:

    RecordStore   = MODEL       the data and the rules (no windows at all)
    RecordDialog  = VIEW        the Add / Edit pop-up window
    MainWindow    = VIEW        the main window with the table
    Controller    = CONTROLLER  connects the buttons to the data

HOW TO USE
-----------
1. Put this file in your project folder, with your virtual environment
   activated.
2. Run it:   python records_app_tkinter.py
3. Add a few records, close the program, run it again: they are still there.
4. Then change the record to match YOUR project (see the exercises at
   the bottom).
"""

import json
import os
import tkinter as tk
from tkinter import ttk, messagebox

DATA_FILE = "records.json"
STATUS_OPTIONS = ["Pending", "Confirmed", "Cancelled"]


# =======================================================================
# MODEL: the data and the rules. It never imports or touches a window.
# =======================================================================
class RecordStore:
    """Keeps a list of records and saves them to a JSON file."""

    def __init__(self, filename=DATA_FILE):
        self.filename = filename
        self.records = []          # a list of dictionaries
        self.next_id = 1           # every record gets its own unique id
        self.load()

    def load(self):
        """Read the records from the file, if the file exists."""
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.records = data.get("records", [])
        self.next_id = data.get("next_id", 1)

    def save(self):
        """Write all records to the file."""
        data = {"next_id": self.next_id, "records": self.records}
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    @staticmethod
    def validate(name, status):
        """Return an error message if the input is invalid, else None."""
        if not name.strip():
            return "Please enter a name."
        if status not in STATUS_OPTIONS:
            return "Please choose a valid status."
        return None

    def add(self, name, status):
        record = {"id": self.next_id, "name": name.strip(), "status": status}
        self.next_id += 1
        self.records.append(record)
        self.save()
        return record

    def get(self, record_id):
        """Return the record with this id, or None."""
        for record in self.records:
            if record["id"] == record_id:
                return record
        return None

    def update(self, record_id, name, status):
        record = self.get(record_id)
        if record is None:
            return False
        record["name"] = name.strip()
        record["status"] = status
        self.save()
        return True

    def delete(self, record_id):
        before = len(self.records)
        # Build a NEW list without the record. Never remove items from a
        # list while you are looping over that same list.
        self.records = [r for r in self.records if r["id"] != record_id]
        if len(self.records) == before:
            return False
        self.save()
        return True

    def search(self, text):
        """Return the records whose name or status contains the text."""
        text = text.strip().lower()
        if not text:
            return list(self.records)
        return [
            r for r in self.records
            if text in r["name"].lower() or text in r["status"].lower()
        ]


# =======================================================================
# VIEW 1: the Add / Edit dialog (a Toplevel, NOT a second Tk window)
# =======================================================================
class RecordDialog(tk.Toplevel):
    """A modal dialog. Call show() and it returns the data, or None."""

    def __init__(self, parent, title="Add Record", record=None):
        super().__init__(parent)
        self.title(title)
        self.resizable(False, False)
        self.transient(parent)             # stay on top of the main window
        self.result = None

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
            form, values=STATUS_OPTIONS, state="readonly", width=25
        )
        self.status_box.current(0)
        self.status_box.grid(row=1, column=1, pady=5)

        buttons = ttk.Frame(form)
        buttons.grid(row=2, column=0, columnspan=2, pady=(15, 0))
        ttk.Button(buttons, text="Save", command=self.on_save).grid(
            row=0, column=0, padx=5
        )
        ttk.Button(buttons, text="Cancel", command=self.destroy).grid(
            row=0, column=1, padx=5
        )

        if record:                         # Edit mode: fill in the old values
            self.name_entry.insert(0, record["name"])
            self.status_box.set(record["status"])

        self.bind("<Return>", lambda event: self.on_save())
        self.bind("<Escape>", lambda event: self.destroy())
        self.name_entry.focus()

    def show(self):
        """Open the dialog and wait until it is closed."""
        self.wait_visibility()             # the window must be on screen
        self.grab_set()                    # block the main window (modal)
        self.wait_window()                 # pause here until it closes
        return self.result

    def on_save(self):
        name = self.name_entry.get()
        status = self.status_box.get()
        error = RecordStore.validate(name, status)     # the MODEL decides
        if error:
            messagebox.showwarning("Cannot save", error, parent=self)
            self.name_entry.focus()
            return
        self.result = {"name": name.strip(), "status": status}
        self.destroy()


# =======================================================================
# VIEW 2: the main window. It only shows things and reports clicks.
# =======================================================================
class MainWindow(tk.Tk):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title("Records Manager")
        self.geometry("560x380")
        self.minsize(460, 300)
        self._build_menu()
        self._build_widgets()
        self._bind_keys()

    def _build_menu(self):
        menubar = tk.Menu(self)
        file_menu = tk.Menu(menubar, tearoff=False)
        file_menu.add_command(
            label="New record   Ctrl+N", command=self.controller.on_add
        )
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.destroy)
        menubar.add_cascade(label="File", menu=file_menu)
        self.config(menu=menubar)

    def _build_widgets(self):
        self.columnconfigure(0, weight=1)      # let the table stretch
        self.rowconfigure(1, weight=1)

        top = ttk.Frame(self, padding=(10, 10, 10, 5))
        top.grid(row=0, column=0, sticky="ew")
        ttk.Label(top, text="Search:").pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(top, textvariable=self.search_var, width=30)
        search_entry.pack(side="left", padx=5)
        search_entry.bind("<KeyRelease>", lambda e: self.controller.refresh())

        middle = ttk.Frame(self, padding=(10, 0))
        middle.grid(row=1, column=0, sticky="nsew")
        middle.columnconfigure(0, weight=1)
        middle.rowconfigure(0, weight=1)

        self.table = ttk.Treeview(
            middle, columns=("id", "name", "status"),
            show="headings", selectmode="browse",
        )
        self.table.heading("id", text="ID")
        self.table.heading("name", text="Name")
        self.table.heading("status", text="Status")
        self.table.column("id", width=50, anchor="center", stretch=False)
        self.table.column("name", width=250)
        self.table.column("status", width=120)
        self.table.grid(row=0, column=0, sticky="nsew")

        scroll = ttk.Scrollbar(middle, command=self.table.yview)
        scroll.grid(row=0, column=1, sticky="ns")
        self.table.configure(yscrollcommand=scroll.set)

        bar = ttk.Frame(self, padding=10)
        bar.grid(row=2, column=0, sticky="ew")
        ttk.Button(bar, text="Add", command=self.controller.on_add).pack(
            side="left", padx=(0, 5)
        )
        self.edit_button = ttk.Button(
            bar, text="Edit", command=self.controller.on_edit
        )
        self.edit_button.pack(side="left", padx=5)
        self.delete_button = ttk.Button(
            bar, text="Delete", command=self.controller.on_delete
        )
        self.delete_button.pack(side="left", padx=5)

        self.status_text = tk.StringVar(value="Ready")
        ttk.Label(self, textvariable=self.status_text, relief="sunken",
                  anchor="w", padding=(8, 2)).grid(row=3, column=0, sticky="ew")

        self.table.bind("<<TreeviewSelect>>", lambda e: self._update_buttons())
        self._update_buttons()

    def _bind_keys(self):
        self.bind("<Control-n>", lambda e: self.controller.on_add())
        self.bind("<Delete>", lambda e: self.controller.on_delete())
        self.table.bind("<Double-1>", lambda e: self.controller.on_edit())

    def _update_buttons(self):
        """Only enable Edit and Delete when a row is selected."""
        state = "normal" if self.get_selected_id() is not None else "disabled"
        self.edit_button.config(state=state)
        self.delete_button.config(state=state)

    # ---- methods the controller uses; no data rules live here ----
    def show_records(self, records):
        for item in self.table.get_children():
            self.table.delete(item)
        for r in records:
            # iid = the record's id, so selection() gives us the id directly
            self.table.insert("", "end", iid=str(r["id"]),
                              values=(r["id"], r["name"], r["status"]))
        self._update_buttons()

    def get_selected_id(self):
        selected = self.table.selection()      # a tuple like ("3",)
        return int(selected[0]) if selected else None

    def get_search_text(self):
        return self.search_var.get()

    def set_status(self, text):
        self.status_text.set(text)


# =======================================================================
# CONTROLLER: connects the view to the model
# =======================================================================
class Controller:
    def __init__(self, store):
        self.store = store
        self.view = MainWindow(self)
        self.refresh()

    def run(self):
        self.view.mainloop()

    def refresh(self):
        """Ask the model for the records, then ask the view to show them."""
        records = self.store.search(self.view.get_search_text())
        self.view.show_records(records)
        self.view.set_status(f"{len(records)} record(s) shown")

    def on_add(self):
        result = RecordDialog(self.view, "Add Record").show()
        if result:
            self.store.add(result["name"], result["status"])
            self.refresh()
            self.view.set_status(f"Added {result['name']}")

    def on_edit(self):
        record_id = self.view.get_selected_id()
        if record_id is None:
            messagebox.showinfo("Select a record",
                                "Please select a record first.",
                                parent=self.view)
            return
        record = self.store.get(record_id)
        result = RecordDialog(self.view, "Edit Record", record).show()
        if result:
            self.store.update(record_id, result["name"], result["status"])
            self.refresh()
            self.view.set_status(f"Updated {result['name']}")

    def on_delete(self):
        record_id = self.view.get_selected_id()
        if record_id is None:
            return
        record = self.store.get(record_id)
        sure = messagebox.askyesno(
            "Confirm delete",
            f"Delete the record for {record['name']}?\n"
            "This cannot be undone.",
            parent=self.view,
        )
        if sure:
            self.store.delete(record_id)
            self.refresh()
            self.view.set_status(f"Deleted {record['name']}")


if __name__ == "__main__":
    Controller(RecordStore()).run()

# EXERCISES (use YOUR OWN project's data)
# 1. Change the fields. Replace "name" and "status" with the fields your
#    project needs (for example room_number and type). You will need to
#    change: the dialog, the Treeview columns, validate(), and search().
# 2. Add a third field and make validate() reject bad values.
# 3. Add a "Delete all" item to the File menu. Where should the code that
#    deletes the data go: the view, the model or the controller? Why?
# 4. Click a column heading to sort the table (hint: Treeview heading
#    command=...). Which class should do the sorting?
