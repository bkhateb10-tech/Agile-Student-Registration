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
```
