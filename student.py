# student.py
# This program demonstrates Object-Oriented Programming (OOP)
# using a Student class and Python data structures.

import re  # Used for the optional email validation


# -------------------------
# Part 1: Student Class
# -------------------------
class Student:
    def __init__(self, name, email, grades):
        # Initialize student attributes
        self.name = name
        self.email = email
        self.grades = grades  # list of integers

    def add_grade(self, grade):
        # Add a grade to the student's grade list
        self.grades.append(grade)

    def average_grade(self):
        # Calculate and return the average grade
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        # Display student information
        print("Name:", self.name)
        print("Email:", self.email)
        print("Grades:", self.grades)

    def grades_tuple(self):
        # Return grades as an immutable tuple
        return tuple(self.grades)


# -------------------------
# Part 2: Create Students
# -------------------------
student1 = Student("Alice", "alice@test.com", [85, 90])
student2 = Student("Bob", "bob@test.com", [78, 88])
student3 = Student("Charlie", "charlie@test.com", [92, 95])

# Add two new grades to each student
student1.add_grade(93)
student1.add_grade(87)

student2.add_grade(90)
student2.add_grade(85)

student3.add_grade(88)
student3.add_grade(91)

students = [student1, student2, student3]

# Display info and average grade
for student in students:
    student.display_info()
    print("Average Grade:", student.average_grade())
    print("-" * 30)


# -------------------------
# Part 3: Dictionary & Set
# -------------------------
student_dict = {
    student.email: student for student in students
}


def get_student_by_email(email):
    # Safely get a student from the dictionary
    return student_dict.get(email)


# Create a set of all unique grades
unique_grades = set()
for student in students:
    for grade in student.grades:
        unique_grades.add(grade)

print("Unique grades across all students:", unique_grades)
print("-" * 30)


# -------------------------
# Part 4: Tuple Immutability
# -------------------------
grades_as_tuple = student1.grades_tuple()

try:
    grades_as_tuple[0] = 100
except TypeError:
    print("Tuples are immutable and cannot be changed.")
print("-" * 30)


# -------------------------
# Part 5: List Operations
# -------------------------
for student in students:
    removed_grade = student.grades.pop()
    print(f"{student.name} removed last grade: {removed_grade}")
    print("First grade:", student.grades[0])
    print("Last grade:", student.grades[-1])
    print("Number of grades:", len(student.grades))
    print("-" * 30)


# -------------------------
# Part 6: Bonus (Optional)
# -------------------------
def is_valid_email(email):
    # Validate email using regex
    pattern = r"^[a-zA-Z]+@[a-zA-Z]+\.[a-zA-Z]+$"
    return re.match(pattern, email)


valid_count = 0
high_grade_count = 0

for student in students:
    if is_valid_email(student.email):
        valid_count += 1

    for grade in student.grades:
        if grade > 90:
            high_grade_count += 1

print("Valid student emails:", valid_count)
print("Grades above 90:", high_grade_count)
