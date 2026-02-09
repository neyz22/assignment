name = input("Enter student name: ")
age = int(input("Enter age: "))
marks = float(input("Enter marks out of 100: "))
print("\nData Types:")
print("Name:", type(name))
print("Age:", type(age))
print("Marks:", type(marks))

bonus = marks * 0.05
total_marks = marks + bonus

if total_marks >= 80:
    grade = "A"
elif total_marks >= 70:
    grade = "B"
elif total_marks >= 60:
    grade = "C"
elif total_marks >= 50:
    grade = "D"
else:
    grade = "Fail"

print("\n--- Student Results ---")
print("Name:", name)
print("Age:", age)
print("Marks:", marks)
print("Bonus:", bonus)
print("Total Marks:", total_marks)
print("Grade:", grade)
