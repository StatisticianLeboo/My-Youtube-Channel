"""
PYTHON FUNDAMENTALS, PART 2 — Operators to File Handling
=====================================================================
Companion script for Chapter 4, Part 1 (Session 4B) — Desktop
Application Unit (0613 551 18A).

This picks up exactly where intro_to_python.py left off. That script
covered variables, data types, conditions, loops, functions and PEP8.
This one covers: Operators, Control Structures (in full), the
Objects/Functions/Methods distinction, Data Structures (arrays,
pointers, queues, stacks, classes), and File Handling.

HOW TO USE THIS FILE
---------------------
1. Run it top to bottom:   python operators_to_filehandling.py
   ...or run it section by section in VS Code using "Run Cell"
   on each "# %%" marker (no Jupyter needed).
2. Read every comment before reading the output — try to predict
   what will print BEFORE you run each section.
3. Each section ends with an exercise. Do it using data from YOUR
   OWN group project, not just the examples here.
"""

# %% ===================================================================
# SECTION 1: OPERATORS
# =======================================================================
# Operators combine, compare and manipulate values.

mark = 72
max_mark = 100

# --- Arithmetic: + - * / // % ** ---
print("Arithmetic:")
print("  mark + 5       =", mark + 5)
print("  mark / 2       =", mark / 2)      # true division -> float
print("  mark // 2      =", mark // 2)     # floor division -> rounds DOWN
print("  mark % 10      =", mark % 10)     # remainder (modulo)
print("  2 ** 3         =", 2 ** 3)        # exponent (2 to the power 3)

# --- Comparison: == != > < >= <= ---
print("\nComparison:")
print("  mark >= 50     =", mark >= 50)
print("  mark == 100    =", mark == 100)

# --- Logical: and, or, not ---
is_active = True
has_paid_fees = False
print("\nLogical:")
print("  is_active and has_paid_fees =", is_active and has_paid_fees)
print("  is_active or has_paid_fees  =", is_active or has_paid_fees)
print("  not has_paid_fees           =", not has_paid_fees)

# --- Assignment shorthand: += -= *= /= ---
total = 0
for m in [70, 85, 60]:
    total += m                              # same as: total = total + m
print("\nAssignment shorthand total:", total)

# --- Membership: in, not in ---
grade_list = ["A", "B", "C", "D", "F"]
print("\nMembership:")
print("  'A' in grade_list     =", "A" in grade_list)
print("  'Z' not in grade_list =", "Z" not in grade_list)

# --- Identity: is, is not  (NOT the same as ==  — see interview Q2!) ---
a = [1, 2, 3]
b = [1, 2, 3]
print("\nIdentity vs equality:")
print("  a == b (same VALUES)   =", a == b)
print("  a is b (same OBJECT?)  =", a is b)

# EXERCISE 1: Using data from your own project (e.g. a booking's total
# cost, or a room's capacity), write one example each of an arithmetic,
# a comparison, and a logical operator.


# %% ===================================================================
# SECTION 2: CONTROL STRUCTURES (full set)
# =======================================================================

# --- 2a. Sequential: runs top to bottom, nothing special needed ---
print("Step 1")
print("Step 2")
print("Step 3")

# --- 2b. Selection: if / elif / else ---
mark = 58
if mark >= 70:
    grade = "A"
elif mark >= 60:
    grade = "B"
elif mark >= 50:
    grade = "C"
else:
    grade = "F"
print(f"\nmark {mark} -> grade {grade}")

# --- 2c. 'Switch statements' — Python's two approaches ---
# Python has NO traditional switch statement. Two ways to get the
# same effect:

# (i) Dictionary dispatch — the classic pre-3.10 workaround
booking_status = "confirmed"
status_actions = {
    "pending": "Awaiting payment",
    "confirmed": "Room reserved",
    "cancelled": "Room released",
}
print("Dict dispatch:", status_actions.get(booking_status, "Unknown status"))

# (ii) match/case — the modern (Python 3.10+) real switch equivalent
match booking_status:
    case "pending":
        print("match/case: Awaiting payment")
    case "confirmed":
        print("match/case: Room reserved")
    case "cancelled":
        print("match/case: Room released")
    case _:                      # catches anything not listed above
        print("match/case: Unknown status")

# --- 2d. Iteration: for, while, and the list comprehension shortcut ---
marks = [70, 85, 60, 92, 45]

print("\nfor loop:")
for m in marks:
    print(" ", m)

print("while loop:")
i = 0
while i < len(marks):
    print(" ", marks[i])
    i += 1

print("list comprehension (one line, same result as a for+append loop):")
passed = [m for m in marks if m >= 50]
print(" ", passed)

# EXERCISE 2: Write an if/elif/else AND a match/case that both classify
# a status from your own project (e.g. "available"/"occupied"/
# "maintenance" for a room). Confirm both give the same result.


# %% ===================================================================
# SECTION 3: OBJECTS vs FUNCTIONS vs METHODS — the key distinction
# =======================================================================
# These three terms are often confused. Here they are, side by side.

# A FUNCTION stands alone — it doesn't belong to anything.
def calculate_grade(mark):
    """A function: callable on its own, not attached to any object."""
    return "Pass" if mark >= 50 else "Fail"

print("Function call:", calculate_grade(72))

# A CLASS is a blueprint. An OBJECT is one instance made from it.
class Student:
    """Represents one student."""

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # A METHOD is a function that lives INSIDE a class, and is called
    # using dot notation on an object — e.g. amina.average().
    def average(self):
        """A method: belongs to this specific Student object."""
        return sum(self.marks) / len(self.marks) if self.marks else 0

    def passed(self):
        """Another method — note it can call another method (self.average())."""
        return self.average() >= 50


amina = Student("Amina", [70, 85, 60])     # amina is an OBJECT (an instance of Student)
print("Method call: amina.average() =", amina.average())
print("Method call: amina.passed()  =", amina.passed())

print("\nSummary:")
print("  calculate_grade(72)  -> a FUNCTION, called directly")
print("  amina.average()      -> a METHOD, called ON an OBJECT (amina)")
print("  Student               -> the CLASS (blueprint) that amina was built from")

# EXERCISE 3: Write a class for your own project's main data entity
# (e.g. Room, Book, Booking). Give it an __init__ and at least one
# method that uses self to work with that object's own data.


# %% ===================================================================
# SECTION 4: DATA STRUCTURES
# =======================================================================
# The curriculum names these using C++/Java terms. Here's how each one
# maps onto Python.

# --- Arrays -> Python lists ---
# Python has no separate fixed-size "array" type in the core language.
# A list does the job, and is more flexible (can grow/shrink).
room_numbers = [101, 102, 103, 104]
room_numbers.append(105)
print("Arrays (as a Python list):", room_numbers)

# --- Pointers -> Python's reference model ---
# Python has NO explicit pointer syntax (no * or &, unlike C++).
# Every variable name is simply a reference bound to an object.
# This is easy to demonstrate: two names can point to the SAME list.
list_a = [1, 2, 3]
list_b = list_a            # list_b is now a reference to the SAME object as list_a
list_b.append(4)
print("Pointers/reference model: list_a =", list_a, " (changed, even though we only touched list_b!)")
print("id(list_a) == id(list_b):", id(list_a) == id(list_b))   # id() shows the memory reference

# --- Queues -> collections.deque (First In, First Out) ---
from collections import deque
booking_queue = deque()
booking_queue.append("Booking #1")   # joins the back of the queue
booking_queue.append("Booking #2")
next_to_process = booking_queue.popleft()   # removes from the FRONT
print("Queue (FIFO): processed", next_to_process, "| remaining:", list(booking_queue))

# --- Stacks -> a plain list used as Last In, First Out ---
undo_stack = []
undo_stack.append("Added room 101")     # push
undo_stack.append("Edited room 102")    # push
last_action = undo_stack.pop()          # pop — removes from the END
print("Stack (LIFO): undoing ->", last_action, "| remaining:", undo_stack)

# --- Classes -> already covered above (Section 3) ---
print("Classes: see the Student class above — the blueprint for an object.")

# EXERCISE 4: For your own project, decide which structure fits: would
# a queue or a stack make more sense for handling booking requests in
# the order they arrive? Justify your answer in one sentence.


# %% ===================================================================
# SECTION 5: FILE HANDLING
# =======================================================================
# Before real databases (next chapter), it's useful to know how to
# read and write plain files directly.

# --- Writing a plain text file (the modern, correct way: a 'with' block) ---
# 'with' automatically closes the file for you, even if an error happens.
with open("students.txt", "w") as f:
    f.write("Amina,72\n")
    f.write("John,45\n")

# --- Reading it back ---
with open("students.txt", "r") as f:
    print("Text file contents:")
    for line in f:
        print(" ", line.strip())        # .strip() removes the trailing newline

# --- Appending (adds to the end, doesn't erase what's there) ---
with open("students.txt", "a") as f:
    f.write("Grace,88\n")

# --- Working with CSV (common for exporting tabular data, e.g. a mark sheet) ---
import csv
with open("marks.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "mark"])          # header row
    writer.writerow(["Amina", 72])
    writer.writerow(["John", 45])

with open("marks.csv", "r") as f:
    reader = csv.reader(f)
    print("\nCSV file contents:")
    for row in reader:
        print(" ", row)

# --- Working with JSON (common for structured/nested data, e.g. a full record) ---
import json
student_record = {"name": "Amina", "marks": [70, 85, 60], "active": True}
with open("student.json", "w") as f:
    json.dump(student_record, f)

with open("student.json", "r") as f:
    loaded = json.load(f)
    print("\nJSON file contents:", loaded)

# EXERCISE 5: Write your own project's main entity (e.g. one room, one
# booking) out to a CSV file, then read it back and print it.


# %% ===================================================================
# END OF SCRIPT
# =======================================================================
if __name__ == "__main__":
    print("\nAll sections ran successfully.")
    print("You have now covered the FULL 3.2 fundamentals block:")
    print("Operators, Control Structures, Objects/Functions/Methods,")
    print("Data Structures, and File Handling.")
    print("Next: Chapter 4, Part 2 — building a real GUI with Tkinter.")
