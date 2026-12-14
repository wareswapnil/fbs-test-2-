
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(self.name, self.marks)


try:
    students = []

    n = int(input("Enter number of students: "))

    for i in range(n):
        print("\nEnter details of student", i + 1)

        name = input("Enter name: ")
        marks = float(input("Enter marks: "))

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")

        students.append(Student(name, marks))

    # Sorting without sort() using Bubble Sort
    for i in range(n):
        for j in range(0, n - i - 1):

            if students[j].marks < students[j + 1].marks:
                students[j], students[j + 1] = students[j + 1], students[j]

    # Display sorted students
    print("\nStudents arranged according to marks:")

    for s in students:
        s.display()

    # Store data in file
    with open("students.txt", "w") as file:
        for s in students:
            file.write(f"{s.name} - {s.marks}\n")

    print("\nData successfully stored in students.txt")

except ValueError as e:
    print("Invalid Input:", e)

except PermissionError:
    print("Error: Permission denied to access the file.")

except OSError as e:
    print("File handling error:", e)

except Exception as e:
    print("Unexpected error:", e)
