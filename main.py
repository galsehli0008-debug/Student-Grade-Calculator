
def calculate_grade(total):
    if total >= 90:
        return "A"
    elif total >= 80:
        return "B"
    elif total >= 70:
        return "C"
    elif total >= 60:
        return "D"
    else:
        return "F"

num_students = int(input("Enter the number of students: "))

counter = 1

while counter <= num_students:
    print("\nStudent", counter)

    name = input("Enter student name: ")

    homework = float(input("Enter homework score out of 20: "))
    midterm = float(input("Enter midterm score out of 30: "))
    final_exam = float(input("Enter final exam score out of 50: "))

    total = homework + midterm + final_exam

    grade = calculate_grade(total)

    print("\nStudent Name:", name)
    print("Total Score:", total)
    print("Letter Grade:", grade)

    counter = counter + 1

print("\nProgram finished.")
