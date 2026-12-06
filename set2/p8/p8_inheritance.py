

# Name: Angelo V. Dela Llarte
# Section: IV-BSIT A
# Activity : P8: Student Management System with Classes 
# Date: December 2, 2026
    


class Person:
  # A person class with a name and age. This is the parent class for Student and Teacher.

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I am {self.name}, {self.age} years old.")


class Student(Person):
  #a child class that inherits from Person and adds a course and grade. 

    def __init__(self, name, age, course, grade):
        super().__init__(name, age)  # reuse the parent's __init__
        self.course = course
        self.grade = grade

    def introduce(self):  # overrides Person.introduce()
        print(f"Hi, I am {self.name}, {self.age} years old. "
              f"I am a {self.course} student with a grade of {self.grade}.")


class Teacher(Person):
    # a child class that inherits from Person and adds a subject and years of experience.
    def __init__(self, name, age, subject, years):
        super().__init__(name, age)
        self.subject = subject
        self.years = years

    def introduce(self):  # overrides Person.introduce()
        print(f"Good day, I am Prof. {self.name}. "
              f"I teach {self.subject} and have {self.years} years of experience.")


def main():
    # Objects of different classes placed in one list
    people = [
        Person("Alex Mendoza", 40),
        Student("Mark Reyes", 21, "BSIT", 88),
        Student("Ella Santos", 20, "BSIT", 92),
        Teacher("Ramon Bautista", 45, "Python Programming", 15),
    ]

    print("=== Polymorphism Demo ===")
    for person in people:
        person.introduce()  # same method call, different output per class


if __name__ == "__main__":
    main()

# This program shows inheritance because Student and Teacher get the name and age attributes
# from the parent class Person, and they call super().__init__() to reuse Person's setup code.
# Each child class then adds its own attributes, such as course and subject. It shows
# polymorphism because Person, Student, and Teacher all have an introduce() method that
# behaves differently. When the loop calls person.introduce() on every object in the list,
# Python automatically runs the correct version for each object's class.
