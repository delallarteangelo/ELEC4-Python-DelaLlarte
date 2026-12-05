

# Name: Angelo V. Dela Llarte
# Section: IV-BSIT A
# Activity : P7: Student Management System with Classes 
# Date: December 2, 2026
    


class Subject: #A subject with a code and title.

    def __init__(self, code, title):
        self.code = code
        self.title = title

    def get_label(self):
        return f"{self.code} - {self.title}"


class Student: #A student with an ID, name, and grade. The grade is a private attribute that can only be accessed or modified through getter and setter methods.
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0          # private attribute
        self.set_grade(grade)     # validated through the setter

    def get_grade(self): #will return the grade of the student
        return self.__grade

    def set_grade(self, new_grade): #will set the grade of the student if it is valid (between 0 and 100), otherwise it will print an error message and return False
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        print(f"Invalid grade ({new_grade}) for {self.name}. It must be from 0 to 100 only.")
        return False

    def display(self):
        print(f"ID: {self.student_id} | Name: {self.name} | Grade: {self.__grade}")

    def update_info(self, name=None, grade=None): #will update the name and/or grade of the student if provided. If the grade is invalid, it will not update it.
        if name is not None:
            self.name = name
        if grade is not None:
            self.set_grade(grade)


class Section:


    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []  # list of Student objects

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\n=== Section: {self.section_name} | Subject: {self.subject.get_label()} ===")
        for student in self.students:
            student.display()


def main():
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("IV-BSIT A", subject)

    # Create three student objects
    s1 = Student("2023-101", "Mark Reyes", 88)
    s2 = Student("2023-102", "Ella Santos", 92)
    s3 = Student("2023-103", "Paolo Bautista", 85)
    for student in (s1, s2, s3):
        section.add_student(student)

    section.list_students()

    # Update Student 1: the invalid grade is rejected, then a valid one is accepted
    print("\n--- Updating Student 1 ---")
    s1.update_info(name="Mark Anthony Reyes", grade=176)
    s1.update_info(grade=95)

    section.list_students()


if __name__ == "__main__":
    main()
