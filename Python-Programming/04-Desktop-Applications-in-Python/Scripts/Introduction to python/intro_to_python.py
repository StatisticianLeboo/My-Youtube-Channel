"""
INTRO TO PYTHON — Desktop Application Unit (0613 551 18A), Chapter 4
=====================================================================
Companion script for Chapter 4, Part 1 (Sessions 4A/4B).

HOW TO USE THIS FILE
---------------------
1. Open this file in VS Code, inside your project's activated virtual
   environment (see the "Hands-on setup" steps in your Chapter 4 notes).
2. Run the whole file at once:      python intro_to_python.py
   ...or run it section by section using VS Code's "Run Cell" feature
   (the "# %%" markers below create runnable cells, like a notebook,
   without needing Jupyter installed).
3. Read every comment — they explain WHY, not just WHAT. The printed
   output is there so you can see exactly what each line produces.
4. At the end of each section is a short exercise. Try it yourself
   before scrolling further.

This script intentionally keeps every example tied to the kind of data
your own group project deals with (students, marks, bookings, items),
so you can see directly how each concept applies to YOUR app.
"""

# %% ===================================================================
# SECTION 1: VARIABLES & DATA TYPES
# =======================================================================
# Python is dynamically typed: you do NOT declare a type before a
# variable name (unlike C++/Java's `int age = 23;`). The variable is
# created the moment you assign it a value, and Python figures out the
# type automatically.

student_name = "Amina"        # str   -> text
age = 23                      # int   -> whole number
gpa = 3.8                     # float -> decimal number
is_active = True              # bool  -> True / False (capital letters!)
graduation_year = None        # NoneType -> deliberately "no value yet"

# f-strings are the modern, preferred way to build output text.
# Put the variable name directly inside { } inside a string marked f"...".
print(f"{student_name} is {age} years old, GPA {gpa}, active: {is_active}")

# input() ALWAYS returns a string — even if the user types a number.
# You must convert it yourself if you need a number.
# Example (commented out so the script can run without pausing):
# raw_mark = input("Enter a mark: ")   # raw_mark is a string, e.g. "72"
# mark = int(raw_mark)                  # now mark is an integer, 72

# EXERCISE 1: Create three variables describing one record from YOUR
# project (e.g. a room number, a book title, a booking status) and
# print them in a single f-string.


# %% ===================================================================
# SECTION 2: DATA STRUCTURES
# =======================================================================
# Python's main built-in collections. Pick the right one for the job.

# --- list: ordered, CHANGEABLE (mutable). Python's main "array" type. ---
marks = [70, 85, 60, 92]
marks.append(78)              # add an item to the end
marks[0] = 75                 # change an existing item by position (index)
print("List (marks):", marks)

# --- tuple: ordered, UNCHANGEABLE (immutable). Use when data must not change. ---
coordinates = (6.1, 35.7)     # e.g. a fixed location, never meant to change
print("Tuple (coordinates):", coordinates)

# --- dict: key-value pairs. Python's main "record" / lookup structure. ---
student = {
    "name": "Amina",
    "age": 23,
    "marks": [70, 85, 60],
}
print("Dict value lookup:", student["name"])      # get a value by its key
student["gpa"] = 3.8                               # add a new key-value pair
print("Dict (student):", student)

# --- set: unordered, NO duplicates. Good for fast membership checks. ---
enrolled_ids = {101, 102, 103, 102}   # the duplicate 102 is dropped automatically
print("Set (enrolled_ids):", enrolled_ids)
print("Is 101 enrolled?", 101 in enrolled_ids)

# EXERCISE 2: Build a dict representing ONE record from your own project
# (e.g. a room, a book, a booking) with at least 3 key-value pairs.


# %% ===================================================================
# SECTION 3: CONDITIONS — if / elif / else, and match/case
# =======================================================================
# Selection structures let your program choose between different paths.

mark = 72

if mark >= 70:
    grade = "A"
elif mark >= 60:
    grade = "B"
elif mark >= 50:
    grade = "C"
else:
    grade = "F"

print(f"Mark {mark} -> Grade {grade}")

# --- "switch statements" in Python ---
# IMPORTANT: Python historically has NO switch statement at all.
# For years, developers used if/elif chains (above) or a dictionary
# mapping each possible value to an action, like this:

status = "approved"

status_messages = {
    "pending": "Awaiting approval",
    "approved": "Confirmed",
    "rejected": "Not approved",
}
print(status_messages.get(status, "Unknown status"))   # .get() handles unknown keys safely

# Since Python 3.10, there is a REAL switch-style structure: match/case.
# This is the modern, preferred way to write this kind of logic.
match status:
    case "pending":
        print("Awaiting approval")
    case "approved":
        print("Confirmed")
    case "rejected":
        print("Not approved")
    case _:                        # the underscore _ means "anything else"
        print("Unknown status")

# EXERCISE 3: Write an if/elif/else chain that classifies a room's
# availability status from your own project (e.g. "available",
# "occupied", "maintenance"), then rewrite it using match/case.


# %% ===================================================================
# SECTION 4: LOOPS
# =======================================================================
# for loops: repeat over a known sequence (a list, a range of numbers...)
for m in marks:
    print(f"  mark: {m}")

# while loops: repeat until a condition becomes False
attempts = 0
while attempts < 3:
    print(f"  attempt {attempts + 1}")
    attempts += 1                  # same as: attempts = attempts + 1

# List comprehension: the Pythonic (idiomatic) shortcut for building a
# new list from a loop, in a single line. Prefer this once you're
# comfortable reading it — it's considered better Python style.
passed_marks = [m for m in marks if m >= 50]          # keep only passing marks
squared = [m * m for m in range(5)]                   # 0,1,4,9,16
print("Passed marks:", passed_marks)
print("Squares:", squared)

# EXERCISE 4: Using a for loop, print every item in `marks` that is
# above 80. Then write the same thing as a one-line list comprehension.


# %% ===================================================================
# SECTION 5: FUNCTIONS
# =======================================================================
# A function is a named, reusable block of code. Use `def`, parameters,
# and `return` to send a result back out.

def calculate_grade(mark):
    """
    Return a letter grade for a given numeric mark.

    Parameters:
        mark (int): a score between 0 and 100

    Returns:
        str: the letter grade ("A", "B", "C", or "F")
    """
    if mark >= 70:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C"
    return "F"


def average(mark_list):
    """Return the average of a list of numeric marks. Returns 0 if empty."""
    if not mark_list:          # an empty list is "falsy" in Python
        return 0
    return sum(mark_list) / len(mark_list)


print("Grade for 85:", calculate_grade(85))
print("Average marks:", average(marks))


# A FIRST LOOK AT A CLASS (object-oriented style) — this is the natural
# next step for your own project's main data entity.
class Student:
    """Represents a single student and their marks."""

    def __init__(self, name, marks):
        # __init__ runs automatically whenever a new Student is created.
        self.name = name
        self.marks = marks

    def average_mark(self):
        """Return this student's average mark."""
        return average(self.marks)

    def passed(self):
        """Return True if this student's average mark is 50 or above."""
        return self.average_mark() >= 50


amina = Student("Amina", [70, 85, 60])
print(f"{amina.name}'s average: {amina.average_mark():.1f}, passed: {amina.passed()}")

# EXERCISE 5: Write a function for YOUR project that takes one piece of
# data and returns a decision — e.g. is_room_available(status), or
# calculate_late_fee(days_overdue). Then (stretch goal) wrap it inside
# a class representing your project's main data entity.


# %% ===================================================================
# SECTION 6: PEP8 & DOCUMENTATION — writing Python "properly"
# =======================================================================
# PEP8 is Python's official style guide. Following it is standard
# professional practice, not a matter of personal taste. This whole
# file has been written following these rules — look back through it
# and you'll spot every one of them in use.

# 1. NAMING CONVENTIONS
#    snake_case   -> variables and functions   (student_name, calculate_grade)
#    PascalCase   -> class names                (Student, BookingRequest)
#    ALL_CAPS     -> constants (values that never change)
MAX_MARK = 100
PASS_MARK = 50

# 2. MEANINGFUL NAMES
#    Prefer `student_name` over `sn`, `calculate_grade()` over `calc()`.
#    Code is read far more often than it is written — optimise for the
#    next person reading it (often: you, in two weeks).

# 3. COMMENTS explain WHY, not WHAT.
total = sum(marks)          # BAD comment would be: "add up marks" (obvious)
                             # GOOD comment explains non-obvious reasoning,
                             # e.g. "exclude resit marks from the total" etc.

# 4. DOCSTRINGS document every function/class: what it does, its
#    parameters, and what it returns (see calculate_grade and average
#    above for the standard format). A docstring is the FIRST line
#    inside a function, written as a triple-quoted string.

# 5. CONSISTENT INDENTATION: 4 spaces per level (not tabs, not 2 spaces).
#    VS Code's Python extension does this for you automatically.

# 6. IMPORTS go at the very top of the file (see the structure of this
#    file — this script has none, but in a real project they'd be the
#    first lines, before any code).

print(f"\nPASS_MARK constant: {PASS_MARK} / MAX_MARK constant: {MAX_MARK}")

# EXERCISE 6: Go back through Exercises 1-5 above. Check your own code
# against all 6 PEP8 rules in this section. Fix anything that doesn't
# follow them.


# %% ===================================================================
# END OF SCRIPT
# =======================================================================
if __name__ == "__main__":
    # This block only runs when the file is executed directly
    # (python intro_to_python.py) — not when it's imported elsewhere.
    # This is the standard place to put your program's "entry point".
    print("\nAll sections ran successfully. Now try the 6 exercises above")
    print("using data from YOUR OWN group project, not just these examples.")
