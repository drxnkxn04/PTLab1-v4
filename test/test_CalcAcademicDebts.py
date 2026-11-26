import pytest

from src.CalcAcademicDebts import CalcAcademicDebts
from src.Types import DataType


@pytest.mark.parametrize(('students', 'expected'), [
    ({}, 0),
    ({'Анна': []}, 0),
    ({'Анна': [('математика', 61), ('химия', 100)]}, 0),
    ({'Анна': [('математика', 60)]}, 1),
    ({
        'Анна': [('математика', 60), ('химия', 0)],
        'Олег': [('математика', 100), ('химия', 59)],
        'Ирина': [('математика', 61)],
    }, 2),
])
def test_calc_counts_each_student_once(students: DataType, expected: int):
    assert CalcAcademicDebts(students).calc() == expected
