```python
students = []

def add_student(student_id, name, age, email):
    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "email": email
    }

    students.append(student)
    return True


def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return True
    return False


def list_students():
    return students


def main():
    while True:
        print("\n===== Student Registration System =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_id = input("Student ID: ")
            name = input("Student Name: ")
            age = input("Student Age: ")
            email = input("Student Email: ")

            add_student(student_id, name, age, email)
            print("Student added successfully!")

        elif choice == "2":
            student_id = input("Enter Student ID: ")
            student = find_student(student_id)

            if student:
                print(student)
            else:
                print("Student not found!")

        elif choice == "3":
            student_id = input("Enter Student ID: ")
            if delete_student(student_id):
                print("Student deleted successfully!")
            else:
                print("Student not found!")

        elif choice == "4":
            print(list_students())

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
```
