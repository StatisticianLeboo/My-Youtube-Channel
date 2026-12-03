"""
CHAPTER 5 — YOUR FIRST DESKTOP DIALOG WITH TKINTER
=====================================================================
Companion script for Chapter 5 (Desktop Application Unit 0613 551 18A).

This file builds ONE small dialog, "Add Record", in six small steps.
Each step is a separate function that opens its own window, so you can
run them one at a time and see exactly what each new idea adds.

HOW TO USE THIS FILE
---------------------
1. Open it in VS Code inside your activated virtual environment.
2. Scroll to the very bottom and change the number in  RUN_STEP = 1
   to the step you want to run (1 to 6).
3. Run the file:   python first_dialog_tkinter.py
   A window opens. Close the window to end the program.
4. Read the comments in that step, change something, run it again.
   Breaking it on purpose and reading the error is a great way to learn.

Tkinter comes with Python on Windows and macOS (no install needed).
On some Linux machines you may need:  sudo apt install python3-tk
"""

import os
import tkinter as tk
from tkinter import ttk, messagebox   # ttk = the newer, nicer-looking widgets


def _autoclose(window):
    """Testing helper: if AUTOCLOSE_MS is set, close the window by itself.
    Students can ignore this function completely."""
    ms = os.environ.get("AUTOCLOSE_MS")
    if ms:
        window.after(int(ms), window.destroy)


# %% ===================================================================
# STEP 1: THE WINDOW
# =======================================================================
# Every desktop app starts with one main window object.
def step1_window():
    root = tk.Tk()                      # create the main window (an OBJECT)
    root.title("My First Window")       # a method: sets the title bar text
    root.geometry("400x200")            # width x height in pixels
    _autoclose(root)
    root.mainloop()                     # start the EVENT LOOP (see notes!)
    # Nothing after mainloop() runs until the window is closed.


# %% ===================================================================
# STEP 2: A LABEL AND A BUTTON (your first event)
# =======================================================================
# Widgets are objects that live inside a window. A button needs a
# CALLBACK: a function Tkinter calls when the user clicks it.
def step2_label_button():
    root = tk.Tk()
    root.title("Label and Button")
    root.geometry("400x200")

    label = ttk.Label(root, text="Nobody has clicked yet")
    label.pack(pady=20)                 # pack() places the widget

    def on_click():                     # the callback function
        label.config(text="Button clicked!")   # change a widget's property

    # IMPORTANT: command=on_click   (no brackets!)
    # We hand Tkinter the function itself. It calls it later, on click.
    # command=on_click() would run it immediately, once, at start-up.
    button = ttk.Button(root, text="Click me", command=on_click)
    button.pack()

    _autoclose(root)
    root.mainloop()


# %% ===================================================================
# STEP 3: READING WHAT THE USER TYPED (Entry)
# =======================================================================
def step3_entry():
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

    _autoclose(root)
    root.mainloop()


# %% ===================================================================
# STEP 4: LAYOUT WITH grid() — building a real form
# =======================================================================
# pack() is quick, but forms are easier with grid(): rows and columns,
# like a table. RULE: never mix pack() and grid() in the SAME container.
def step4_grid_form():
    root = tk.Tk()
    root.title("Add Record")
    root.geometry("380x240")

    form = ttk.Frame(root, padding=15)   # a Frame groups widgets
    form.grid(row=0, column=0, sticky="nsew")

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
    status_box.current(0)                       # select the first option
    status_box.grid(row=1, column=1, pady=5)

    send_email = tk.BooleanVar(value=True)   # tracks the checkbox
    ttk.Checkbutton(form, text="Send confirmation", variable=send_email).grid(
        row=2, column=1, sticky="w", pady=5
    )

    ttk.Button(form, text="Save").grid(row=3, column=0, pady=15)
    ttk.Button(form, text="Cancel", command=root.destroy).grid(
        row=3, column=1, sticky="w"
    )

    _autoclose(root)
    root.mainloop()


# %% ===================================================================
# STEP 5: VALIDATION AND MESSAGE BOXES
# =======================================================================
# Never trust what a user types. Check it, and tell them clearly if
# something is wrong (Nielsen heuristic 9 from Chapter 2).
def step5_validation():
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

    _autoclose(root)
    root.mainloop()


# %% ===================================================================
# STEP 6: THE SAME DIALOG, WRITTEN AS A CLASS (the professional way)
# =======================================================================
# Steps 1-5 put everything in one long function. Real applications
# organise the window as a CLASS: the window is an object, its widgets
# are attributes (self.something), and its actions are methods.
# This is the structure you will use for your group project.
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


def step6_class_dialog():
    app = AddRecordDialog()
    _autoclose(app)
    app.mainloop()
    # mainloop() has returned, so the window is closed. app.result still
    # holds the data (or None if the user cancelled).
    print("Dialog returned:", app.result)


# %% ===================================================================
# CHOOSE WHICH STEP TO RUN
# =======================================================================
RUN_STEP = 6      # <-- change this number (1 to 6), save, and run the file

STEPS = {
    1: step1_window,
    2: step2_label_button,
    3: step3_entry,
    4: step4_grid_form,
    5: step5_validation,
    6: step6_class_dialog,
}

if __name__ == "__main__":
    print(f"Running step {RUN_STEP}. Close the window to finish.")
    STEPS[RUN_STEP]()

# EXERCISES (use YOUR OWN project's data)
# 1. Change the dialog so it collects the fields your project's main
#    entity needs (e.g. Room number + Type, or Book title + Author).
# 2. Add a second validation rule (e.g. the name must be at least 3
#    characters, or a number field must contain only digits).
# 3. Compare your dialog to your Lo-Fi wireframe from Chapter 3. What
#    is different? Adjust the layout until they match.
