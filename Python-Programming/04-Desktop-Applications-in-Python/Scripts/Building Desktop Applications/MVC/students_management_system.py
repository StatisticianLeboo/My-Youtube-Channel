
import json
import os
import tkinter as tk
from tkinter import ttk, messagebox

DATA_FILE = "students.json"


# ============================================================
# MODEL: Handles data storage, validation and business rules
# ============================================================

class StudentStore:

    def __init__(self, filename=DATA_FILE):
        self.filename = filename
        self.students = []
        self.next_id = 1
        self.load()

    def load(self):
        """Load student records from JSON file."""

        if not os.path.exists(self.filename):
            return

        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.students = data.get("students", [])
        self.next_id = data.get("next_id", 1)

    def save(self):
        """Save student records to JSON file."""

        data = {
            "next_id": self.next_id,
            "students": self.students
        }

        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    @staticmethod
    def validate(student_name, course):
        """Validate student details."""

        if not student_name.strip():
            return "Please enter the student's name."

        if not course.strip():
            return "Please enter the course."

        return None

    def add(self, student_name, course):
        """Add a new student record."""

        student = {
            "id": self.next_id,
            "student_name": student_name.strip(),
            "course": course.strip()
        }

        self.next_id += 1
        self.students.append(student)
        self.save()

        return student

    def get(self, student_id):
        """Retrieve a student using their ID."""

        for student in self.students:
            if student["id"] == student_id:
                return student

        return None

    def update(self, student_id, student_name, course):
        """Update an existing student record."""

        student = self.get(student_id)

        if student is None:
            return False

        student["student_name"] = student_name.strip()
        student["course"] = course.strip()

        self.save()
        return True

    def delete(self, student_id):
        """Delete a selected student."""

        before = len(self.students)

        self.students = [
            s for s in self.students
            if s["id"] != student_id
        ]

        if len(self.students) == before:
            return False

        self.save()
        return True

    def search(self, text):
        """Search by student name or course."""

        text = text.strip().lower()

        if not text:
            return list(self.students)

        return [
            s for s in self.students
            if text in s["student_name"].lower()
            or text in s["course"].lower()
        ]


# ============================================================
# VIEW 1: Student Add/Edit Dialog
# ============================================================

class StudentDialog(tk.Toplevel):

    def __init__(self, parent, title="Add Student", student=None):

        super().__init__(parent)

        self.title(title)
        self.resizable(False, False)
        self.transient(parent)

        self.result = None

        form = ttk.Frame(self, padding=15)
        form.grid(row=0, column=0)

        # Student Name
        ttk.Label(
            form,
            text="Student Name:"
        ).grid(row=0, column=0, sticky="w", pady=5)

        self.name_entry = ttk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1, pady=5)

        # Course
        ttk.Label(
            form,
            text="Course:"
        ).grid(row=1, column=0, sticky="w", pady=5)

        self.course_entry = ttk.Entry(form, width=30)
        self.course_entry.grid(row=1, column=1, pady=5)

        # Buttons
        buttons = ttk.Frame(form)
        buttons.grid(row=2, column=0, columnspan=2, pady=(15, 0))

        ttk.Button(
            buttons,
            text="Save",
            command=self.on_save
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            buttons,
            text="Cancel",
            command=self.destroy
        ).grid(row=0, column=1, padx=5)

        # Edit mode: populate existing details
        if student:
            self.name_entry.insert(0, student["student_name"])
            self.course_entry.insert(0, student["course"])

        self.bind("<Return>", lambda event: self.on_save())
        self.bind("<Escape>", lambda event: self.destroy())

        self.name_entry.focus()

    def show(self):
        """Display the dialog and wait for user input."""

        self.wait_visibility()
        self.grab_set()
        self.wait_window()

        return self.result

    def on_save(self):
        """Validate and return the entered student details."""

        student_name = self.name_entry.get()
        course = self.course_entry.get()

        error = StudentStore.validate(student_name, course)

        if error:
            messagebox.showwarning(
                "Cannot Save",
                error,
                parent=self
            )
            self.name_entry.focus()
            return

        self.result = {
            "student_name": student_name.strip(),
            "course": course.strip()
        }

        self.destroy()


# ============================================================
# VIEW 2: Main Application Window
# ============================================================

class MainWindow(tk.Tk):

    def __init__(self, controller):

        super().__init__()

        self.controller = controller

        self.title("Student Records Management System")
        self.geometry("650x420")
        self.minsize(500, 320)

        self._build_menu()
        self._build_widgets()
        self._bind_keys()

    def _build_menu(self):
        """Create the application menu."""

        menubar = tk.Menu(self)

        file_menu = tk.Menu(menubar, tearoff=False)

        file_menu.add_command(
            label="New Student   Ctrl+N",
            command=self.controller.on_add
        )

        file_menu.add_separator()

        file_menu.add_command(
            label="Exit",
            command=self.destroy
        )

        menubar.add_cascade(
            label="File",
            menu=file_menu
        )

        self.config(menu=menubar)

    def _build_widgets(self):
        """Create the search bar, table and buttons."""

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        # Search section
        top = ttk.Frame(self, padding=(10, 10, 10, 5))
        top.grid(row=0, column=0, sticky="ew")

        ttk.Label(
            top,
            text="Search:"
        ).pack(side="left")

        self.search_var = tk.StringVar()

        search_entry = ttk.Entry(
            top,
            textvariable=self.search_var,
            width=35
        )

        search_entry.pack(side="left", padx=5)

        search_entry.bind(
            "<KeyRelease>",
            lambda event: self.controller.refresh()
        )

        # Table section
        middle = ttk.Frame(self, padding=(10, 0))
        middle.grid(row=1, column=0, sticky="nsew")

        middle.columnconfigure(0, weight=1)
        middle.rowconfigure(0, weight=1)

        self.table = ttk.Treeview(
            middle,
            columns=("id", "student_name", "course"),
            show="headings",
            selectmode="browse"
        )

        self.table.heading("id", text="ID")
        self.table.heading("student_name", text="Student Name")
        self.table.heading("course", text="Course")

        self.table.column(
            "id",
            width=60,
            anchor="center",
            stretch=False
        )

        self.table.column("student_name", width=280)
        self.table.column("course", width=180)

        self.table.grid(row=0, column=0, sticky="nsew")

        # Scrollbar
        scroll = ttk.Scrollbar(
            middle,
            command=self.table.yview
        )

        scroll.grid(row=0, column=1, sticky="ns")

        self.table.configure(yscrollcommand=scroll.set)

        # Action buttons
        bar = ttk.Frame(self, padding=10)
        bar.grid(row=2, column=0, sticky="ew")

        ttk.Button(
            bar,
            text="Add Student",
            command=self.controller.on_add
        ).pack(side="left", padx=(0, 5))

        self.edit_button = ttk.Button(
            bar,
            text="Edit",
            command=self.controller.on_edit
        )

        self.edit_button.pack(side="left", padx=5)

        self.delete_button = ttk.Button(
            bar,
            text="Delete",
            command=self.controller.on_delete
        )

        self.delete_button.pack(side="left", padx=5)

        # Status bar
        self.status_text = tk.StringVar(value="Ready")

        ttk.Label(
            self,
            textvariable=self.status_text,
            relief="sunken",
            anchor="w",
            padding=(8, 2)
        ).grid(row=3, column=0, sticky="ew")

        self.table.bind(
            "<<TreeviewSelect>>",
            lambda event: self._update_buttons()
        )

        self._update_buttons()

    def _bind_keys(self):
        """Keyboard shortcuts."""

        self.bind(
            "<Control-n>",
            lambda event: self.controller.on_add()
        )

        self.bind(
            "<Delete>",
            lambda event: self.controller.on_delete()
        )

        self.table.bind(
            "<Double-1>",
            lambda event: self.controller.on_edit()
        )

    def _update_buttons(self):
        """Enable Edit and Delete only when a student is selected."""

        state = (
            "normal"
            if self.get_selected_id() is not None
            else "disabled"
        )

        self.edit_button.config(state=state)
        self.delete_button.config(state=state)

    def show_students(self, students):
        """Display student records in the table."""

        for item in self.table.get_children():
            self.table.delete(item)

        for student in students:

            self.table.insert(
                "",
                "end",
                iid=str(student["id"]),
                values=(
                    student["id"],
                    student["student_name"],
                    student["course"]
                )
            )

        self._update_buttons()

    def get_selected_id(self):
        """Return the selected student's ID."""

        selected = self.table.selection()

        return int(selected[0]) if selected else None

    def get_search_text(self):
        return self.search_var.get()

    def set_status(self, text):
        self.status_text.set(text)


# ============================================================
# CONTROLLER: Connects Model and Views
# ============================================================

class StudentController:

    def __init__(self, store):

        self.store = store

        self.view = MainWindow(self)

        self.refresh()

    def run(self):
        """Start the application."""

        self.view.mainloop()

    def refresh(self):
        """Retrieve records and refresh the table."""

        students = self.store.search(
            self.view.get_search_text()
        )

        self.view.show_students(students)

        self.view.set_status(
            f"{len(students)} student record(s) shown"
        )

    def on_add(self):
        """Handle adding a student."""

        result = StudentDialog(
            self.view,
            "Add Student"
        ).show()

        if result:

            self.store.add(
                result["student_name"],
                result["course"]
            )

            self.refresh()

            self.view.set_status(
                f"Added {result['student_name']}"
            )

    def on_edit(self):
        """Handle editing a student."""

        student_id = self.view.get_selected_id()

        if student_id is None:

            messagebox.showinfo(
                "Select Student",
                "Please select a student first.",
                parent=self.view
            )

            return

        student = self.store.get(student_id)

        result = StudentDialog(
            self.view,
            "Edit Student",
            student
        ).show()

        if result:

            self.store.update(
                student_id,
                result["student_name"],
                result["course"]
            )

            self.refresh()

            self.view.set_status(
                f"Updated {result['student_name']}"
            )

    def on_delete(self):
        """Handle deleting a student."""

        student_id = self.view.get_selected_id()

        if student_id is None:
            return

        student = self.store.get(student_id)

        sure = messagebox.askyesno(
            "Confirm Delete",
            f"Delete the student record for "
            f"{student['student_name']}?\n"
            "This cannot be undone.",
            parent=self.view
        )

        if sure:

            self.store.delete(student_id)

            self.refresh()

            self.view.set_status(
                f"Deleted {student['student_name']}"
            )


# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":

    store = StudentStore()

    app = StudentController(store)

    app.run()
