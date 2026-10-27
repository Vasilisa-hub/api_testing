import pytest
from calculator import add, divide, multiply, subtract, is_palindrome

#add
def test_add_positive():
    assert add(2,3) == 5


def test_add_negative():
    assert add(-2, 5) == 3


@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, -1, -2),
    (10, -4, 6),
])
def test_add_parametrize(a, b, expected):
    assert add(a, b) == expected


#subtract
def test_subtract_positive():
    assert subtract(5, 3) == 2


def test_subtract_negative():
    assert subtract(3,5) == -2

# multiply
def test_multiply_positive():
    assert multiply(3, 4) == 12

def test_multiply_negative():
    assert multiply(-3, 4) == -12

def test_multiply_by_zero():
    assert multiply(123, 0) == 0


#divide
def test_divide_positive():
    assert divide(6, 3) == 2


def test_divide_negative():
    assert divide(-12, 4) == -3

def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(10, 0)

#is_palindrome
def test_is_palindrome_true():
    assert is_palindrome("A man a plan a canal Panama") is True


def test_is_palindrome_false():
    assert is_palindrome("hello") is False


def test_is_palindrome_single_char():
    assert is_palindrome("a") is True



