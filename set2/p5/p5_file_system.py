
# Name: Angelo V. Dela Llarte
# Section: IV-BSIT A
# Activity: P5: Student Information File System 
# Date: November 30, 2026
    


FILENAME = "students.txt" #the file where the records are stored
SEPARATOR = "|" #the character that separates the fields in the file


def load_records(): #will load the records from the file and return a list of dictionaries

    records = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(SEPARATOR)
                if len(parts) != 4:
                    continue  # skip a damaged line
                try:
                    average = float(parts[3])
                except ValueError:
                    continue  # skip a line with a bad average
                records.append({
                    "id": parts[0],
                    "name": parts[1],
                    "section": parts[2],
                    "average": average,
                })
    except FileNotFoundError: #if the file does not exist, it will print a message and return an empty list
        print(f"{FILENAME} not found. Starting with an empty list.")
    return records


def format_record(record): #will format a record as a string with the fields separated by the SEPARATOR character

    return SEPARATOR.join([record["id"], record["name"],
                           record["section"], f"{record['average']:.2f}"])


def save_records(records): #will save the records to the file, overwriting any existing content

    try: #if there is an error while saving the file, it will print an error message,
        with open(FILENAME, "w") as file:
            for record in records:
                file.write(format_record(record) + "\n")
    except OSError as error:
        print("Error: could not save the file:", error)


def append_record(record): #function that adds a new record to the students.txt file
  
    try:
        with open(FILENAME, "a") as file:
            file.write(format_record(record) + "\n")
    except OSError as error:
        print("Error: could not save the file:", error)


def get_text(prompt):
    #ask until the user types a non-empty string that does not contain the SEPARATOR "|" character
    while True:
        text = input(prompt).strip()
        if not text:
            print("This cannot be empty.")
        elif SEPARATOR in text:
            print(f"Please do not use the '{SEPARATOR}' character.")
        else:
            return text


def get_average(prompt):
#ask until the user types a number from 0 to 100
    while True:
        try:
            average = float(input(prompt))
        except ValueError:
            print("Invalid input. The average must be a number.")
            continue
        if 0 <= average <= 100:
            return average
        print("The average must be from 0 to 100.")


def find_record(records, student_id):
#search for a record by student ID (case-insensitive) and return it if found, otherwise return None
    for record in records:
        if record["id"].lower() == student_id.lower():
            return record
    return None


def add_student(records): #function that adds a new student record to the list and saves it to the file
    student_id = get_text("Student ID: ")
    if find_record(records, student_id):
        print("That student ID already exists. Not added.")
        return
    name = get_text("Full name: ")
    section = get_text("Course/Section: ")
    average = get_average("General average: ")
    record = {"id": student_id, "name": name,
              "section": section, "average": average}
    records.append(record)
    append_record(record)
    print("Student added and saved.")


def display_all(records): #display all student records in a formatted table
    if not records:
        print("No records yet.")
        return
    print(f"\n{'ID':<12}{'Name':<25}{'Course/Section':<18}{'Average':>8}")
    print("-" * 63)
    for r in records:
        print(f"{r['id']:<12}{r['name']:<25}{r['section']:<18}{r['average']:>8.2f}")
    print(f"Total records: {len(records)}")


def search_by_id(records): #search for a student record by ID and display it if found
    record = find_record(records, input("Enter student ID to search: ").strip())
    if record is None:
        print("Student not found.")
        return
    print("\n--- Student found ---")
    print("ID             :", record["id"])
    print("Name           :", record["name"])
    print("Course/Section :", record["section"])
    print(f"General average: {record['average']:.2f}")


def update_student(records): #function that updates an existing student record in the list and saves it to the file
    record = find_record(records, input("Enter student ID to update: ").strip())
    if record is None:
        print("Student not found.")
        return
    print("Press Enter to keep the current value.")

    name = input(f"Full name [{record['name']}]: ").strip()
    if name: #if the user entered a new name, check if it contains the SEPARATOR character and update the record if it does not
        if SEPARATOR in name:
            print(f"Name not changed: do not use '{SEPARATOR}'.")
        else:
            record["name"] = name

    section = input(f"Course/Section [{record['section']}]: ").strip()
    if section:
        if SEPARATOR in section:
            print(f"Section not changed: do not use '{SEPARATOR}'.")
        else:
            record["section"] = section

    while True: #ask for the average until the user enters a valid number or presses Enter to keep the current value
        text = input(f"General average [{record['average']:.2f}]: ").strip()
        if not text:
            break
        try:
            average = float(text)
        except ValueError: #if the input is not a number, it will print an error message and ask again
            print("Invalid input. The average must be a number.")
            continue
        if 0 <= average <= 100: #if the average is valid, update the record and break the loop
            record["average"] = average
            break
        print("The average must be from 0 to 100.")

    save_records(records) #save the updated records to the file and print a message indicating that the student was updated and saved
    print("Student updated and saved.")


def main(): #main function that loads the records from the file and displays a menu for the user to choose from
    records = load_records()
    print(f"Loaded {len(records)} record(s) from {FILENAME}.")
    while True:
        print("\n=== Student Information File System ===")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by ID")
        print("4. Update student")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()
        if choice == "1":
            add_student(records)
        elif choice == "2":
            display_all(records)
        elif choice == "3":
            search_by_id(records)
        elif choice == "4":
            update_student(records)
        elif choice == "5":
            print("Program terminated.")
            break
        else:
            print("Invalid choice. Try again.")


main()
