class Student:
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.marks = marks

    def add_bonus(self):
        self.marks += 5

    def display_info(self):
        print("\n--- Student Info ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)

students = []

for i in range(3):
    print(f"\nEnter details for student {i + 1}")
    name = input("Name: ")
    age = int(input("Age: "))
    marks = float(input("Marks: "))

    student = Student(name, age, marks)
    student.add_bonus()
    students.append(student)

for student in students:
    student.display_info()
