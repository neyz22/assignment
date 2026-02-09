class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "Fail"

    def display_info(self):
        print("\n--- Student Information ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
student1 = Student("Ali", 18, 85)
student2 = Student("Brian", 17, 62)

student1.display_info()
student2.display_info()


