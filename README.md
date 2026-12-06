# ELEC4 - Python Programming

**Student Name:** Angelo V. Dela Llarte
**Section:** IV-BSIT-A
**Course:** ELEC4 - Python Programming

## Repository Description

This repository contains my Python programming activities. Each activity demonstrates different Python concepts, such as input validation, functions, custom modules, lists and sets, exception handling, file handling, recursion, classes, and inheritance.

The activities are organized into two sets, each in its own folder on the `main` branch.

## Set 1 - Basic Python Activities

**Folder:** `set1`

| Activity | Description | Folder |
|---|---|---|
| P1 - Student Grade Calculator | A menu program that enters grades with validation (0 to 100), then shows the average, highest, lowest, and a PASSED/FAILED status. | [Open P1](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set1/p1) |
| P2 - Custom Module: student_utils | Splits the grade calculator into a reusable module (`student_utils.py`) and a main program that imports it and prints a dated grade report. | [Open P2](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set1/p2) |
| P3 - Student Record Manager | A menu program that adds, removes, searches, and displays student names using a list and a set, and blocks duplicates. | [Open P3](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set1/p3) |
| P4 - Safe Menu Program | A menu program that divides two numbers and opens a file, handling invalid input, division by zero, and missing files with `try`/`except`/`else`/`finally`. | [Open P4](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set1/p4) |

## Set 2 - Advanced Python Activities

**Folder:** `set2`

| Activity | Description | Folder |
|---|---|---|
| P5 - Student Information File System | A menu program that adds, displays, searches, and updates student records saved in a text file (`students.txt`). | [Open P5](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set2/p5) |
| P6 - Recursion Toolkit | A menu program with recursive functions for factorial, Fibonacci, sum of numbers (1 to n), and searching a list. | [Open P6](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set2/p6) |
| P7 - Student Management System with Classes | Uses `Subject`, `Student`, and `Section` classes, with a private grade that is validated (0 to 100) through getter and setter methods. | [Open P7](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set2/p7) |
| P8 - Inheritance and Polymorphism | A `Person` parent class with `Student` and `Teacher` child classes, each with its own `introduce()` method. | [Open P8](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set2/p8) |

## How to Run the Activities

1. Install [Python](https://www.python.org/downloads/) (version 3.10 or newer recommended).
2. Clone this repository:

   ```bash
   git clone https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte.git
   ```

3. Open the repository folder:

   ```bash
   cd ELEC4-Python-DelaLlarte
   ```

4. Run an activity with its command:
 
| Activity | Command |
|---|---|
| P1 | `python set1/p1/p1_grade_calculator.py` |
| P2 | `python set1/p2/p2_main.py` |
| P3 | `python set1/p3/p3_record_manager.py` |
| P4 | `python set1/p4/p4_exceptions.py` |
| P5 | `cd set2/p5` then `python p5_file_system.py` |
| P6 | `python set2/p6/p6_recursion.py` |
| P7 | `python set2/p7/p7_classes.py` |
| P8 | `python set2/p8/p8_inheritance.py` |

> **Note:** P5 reads and writes `students.txt` in the folder it is run from, so run it from inside `set2/p5` to use the included sample records. On some computers the command is `python3` or `py` instead of `python`. These activities use only Python's built-in modules, so there is nothing to install.

## Screenshots

Each activity has a dedicated `Screenshots` folder containing screenshots of the program execution and required outputs.

- P1: [View Screenshots](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set1/p1/Screenshots)
- P2: [View Screenshots](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set1/p2/Screenshots)
- P3: [View Screenshots](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set1/p3/Screenshots)
- P4: [View Screenshots](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set1/p4/Screenshots)
- P5: [View Screenshots](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set2/p5/Screenshots)
- P6: [View Screenshots](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set2/p6/Screenshots)
- P7: [View Screenshots](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set2/p7/Screenshots)
- P8: [View Screenshots](https://github.com/delallarteangelo/ELEC4-Python-DelaLlarte/tree/main/set2/p8/Screenshots)

## Technologies Used

- Python
- Git
- GitHub
- Visual Studio Code

**Submitted by:** Angelo V. Dela Llarte
**Section:** IV-BSIT-A