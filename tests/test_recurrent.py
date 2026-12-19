from src.package.recurrent import gcd_iterative, gcd_recursive


def test_gcd_iterative():
    assert gcd_iterative(12, 8) == 4


def test_gcd_iterative_negative():
    assert gcd_iterative(-12, 8) == 4


def test_gcd_iterative_zero_first():
    assert gcd_iterative(10, 0) == 10


def test_gcd_iterative_zero():
    assert gcd_iterative(0, 0) == 0


def test_gcd_recursive():
    assert gcd_recursive(12, 8) == 4


def test_gcd_recursive_negative():
    assert gcd_recursive(-12, 8) == 4


def test_gcd_recursive_zero_first():
    assert gcd_recursive(10, 0) == 10


def test_gcd_recursive_zero():
    assert gcd_recursive(0, 0) == 0