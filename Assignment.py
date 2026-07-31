def add_student(students):
    try:
        roll_no = int(input("Enter Roll Number: "))
        name = input("Enter Student Name: ")
        marks = list(map(float, input("Enter marks (space-separated): ").split()))

        students[roll_no] = {
            "Name": name,
            "Marks": marks
        }

    except ValueError:
        print("Error: Invalid input.")

    else:
        print("Student added successfully.")

    finally:
        print("Add Student operation completed.\n")


def search_student(students):
    try:
        roll_no = int(input("Enter Roll Number: "))
        student = students[roll_no]

        print("\nStudent Details")
        print("Roll No:", roll_no)
        print("Name:", student["Name"])
        print("Marks:", student["Marks"])
        print(f"Average: {sum(student['Marks']) / len(student['Marks']):.2f}")

    except ValueError:
        print("Error: Enter a valid roll number.")

    except KeyError:
        print("Error: Student not found.")

    else:
        print("Search completed successfully.")

    finally:
        print("Search operation completed.\n")


def calculate_average(students):
    try:
        total = 0
        count = 0

        for student in students.values():
            total += sum(student["Marks"])
            count += len(student["Marks"])

        average = total / count
        print(f"Overall Average Marks: {average:.2f}")

    except ZeroDivisionError:
        print("Error: No student records available.")

    else:
        print("Average calculated successfully.")

    finally:
        print("Average operation completed.\n")


def menu():
    students = {}

    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Calculate Overall Average")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student(students)

            elif choice == 2:
                search_student(students)

            elif choice == 3:
                calculate_average(students)

            elif choice == 4:
                print("Thank you!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter a valid menu option.")

        except Exception as e:
            print("Unexpected Error:", e)


# Driver Code
menu()