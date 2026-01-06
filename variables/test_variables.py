from variables import (
    instructor, 
    can_teach, 
    students, 
    grade_level,
    pi_with_5_decimals)

# tests

def test_instuctor():
    assert instructor == "Del", f"Expected 'Del', but got {instructor}"

def test_can_teach():
    assert isinstance(can_teach, bool), f"Expected type `bool`, but got {type(can_teach)}"
    assert can_teach is True, f"Expected `True`, but got {can_teach}" 

def test_students():
    assert isinstance(students, list), f"Expected type `list`, but got {type(students)}"
    assert len(students) == 3, f"Expected length `3`, but got {len(students)}"
    assert "Jaico" in students, f"Expected 'Jaico' in list, but got {students}"
    assert "Amya" in students, f"Expected 'Amya' in list, but got {students}"

def test_grade_level():
    assert isinstance(grade_level, int), f"Expected type `int`, but got {type(grade_level)}"
    assert grade_level >= 10 and grade_level <=12, f"Expected grade_level between 10 and 12, but got {grade_level}" 
def test_pi_with_5_decimals():
    assert isinstance(pi_with_5_decimals, float), f"Expected type `float`, but got {type(pi_with_5_decimals)}"
    assert pi_with_5_decimals == 3.14159, f"Expected `3.14159`, but got {pi_with_5_decimals}"