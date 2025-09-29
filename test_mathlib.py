import mathlib
import pytest
import sys


# @pytest.mark.skipif(sys.version_info < (3,0), reason="No need to test")
# @pytest.mark.sum

def test_calculateSumOfTwoNumbers():
    result = mathlib.calculateSumOfTwoNumbers(2,2)
    assert result == 4

def test_calculateMultiplyOfTwoNumbers():
    result = mathlib.calculateMultiplyOfTwoNumbers(2,2)
    assert result == 4

def test_calculateSubtractOfTwoNumber():
    result = mathlib.calculateSubtractOfTwoNumber(2,2)
    assert result == 0

def test_calculateSquareOfNumber():
    result = mathlib.calculateSquareOfNumber(2)
    assert result == 4