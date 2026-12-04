import pytest
from nexus_calc.matrix.operations import add, multiply, determinant


def test_matrix_add():
    assert (add([[1, 2]], [[3, 4]]) == [[4, 6]]).all()


def test_matrix_multiply():
    assert (multiply([[1, 2]], [[3], [4]]) == [[11]]).all()


def test_determinant():
    assert determinant([[1, 2], [3, 4]]) == pytest.approx(-2)
