# ---------------- STUDENT CLASS ----------------
class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def __repr__(self):
        return f"{self.name} ({self.course})"


# ---------------- DATASET (LARGER & DYNAMIC) ----------------
available_courses = [
    "Data Science", "Artificial Intelligence", "Machine Learning",
    "Cyber Security", "Cloud Computing", "Blockchain",
    "Internet of Things", "Big Data Analytics",
    "Python Programming", "Web Development"
]

students = []

# ---------------- DYNAMIC INPUT ----------------
n = int(input("Enter number of students: "))

for i in range(n):
    name = input(f"\nEnter name of student {i+1}: ")
    course = input("Enter course selected: ")
    students.append(Student(name, course))

# ---------------- MEMBERSHIP OPERATOR ----------------
print("\n--- COURSE VALIDATION (Membership Operator) ---")
for student in students:
    if student.course in available_courses:
        print(f"{student.name} enrolled in VALID course: {student.course}(in Operator)")
    else:
        print(f"{student.name} selected INVALID course: {student.course}(not in Operator)")

# ---------------- IDENTITY OPERATOR ----------------
print("\n--- IDENTITY CHECK (Original Example) ---")

if len(students) >= 2:
    if students[0] is students[1]:
        print("Student 1 and Student 2 refer to the SAME object")
    else:
        print("Student 1 and Student 2 refer to DIFFERENT objects")

# Create alias dynamically to show identity
students.append(students[0])
if students[0] is students[-1]:
    print("First student and last student refer to the SAME object (alias)")

# ---------------- IDENTITY OPERATOR (New Functionality) ----------------
print("\n--- IDENTITY CHECK (New Example: Different Objects with Same Data) ---")

# Create two different student objects with same data
student_a = Student("Alice", "Python Programming")
student_b = Student("Alice", "Python Programming")

if student_a is student_b:
    print("student_a and student_b refer to the SAME object")
else:
    print("student_a and student_b refer to DIFFERENT objects")

if student_a is not student_b:
    print("student_a and student_b are indeed different objects (is not)")

# ---------------- OPTIONAL: Check all students for identity ----------------
print("\n--- FULL STUDENT IDENTITY TABLE ---")
for i in range(len(students)):
    for j in range(i + 1, len(students)):
        if students[i] is students[j]:
            print(f"{students[i]} and {students[j]}: SAME object (is)")
        else:
            print(f"{students[i]} and {students[j]}: DIFFERENT objects (is not)")
