```python
import pytest
from student import (
    add_student,
    find_student,
    delete_student,
    list_students,
    students
)


@pytest.fixture(autouse=True)
def clean_students():
    students.clear()


def test_add_student():
    result = add_student("101", "Ahmed", 22, "ahmed@gmail.com")
    assert result is True
    assert len(students) == 1


def test_find_existing_student():
    add_student("102", "Mohamed", 23, "mohamed@gmail.com")
    result = find_student("102")
    assert result is not None
    assert result["name"] == "Mohamed"


def test_find_non_existing_student():
    result = find_student("999")
    assert result is None


def test_delete_existing_student():
    add_student("103", "Ali", 21, "ali@gmail.com")
    result = delete_student("103")
    assert result is True
    assert len(students) == 0


def test_delete_non_existing_student():
    result = delete_student("999")
    assert result is False


def test_list_students():
    add_student("104", "Sara", 20, "sara@gmail.com")
    result = list_students()
    assert len(result) == 1
    assert result[0]["name"] == "Sara"
```
