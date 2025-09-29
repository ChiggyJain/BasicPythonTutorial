from fake_mathlib_pytest_parameterize import calculateSquareOfNumber
import pytest

@pytest.mark.parametrize("input_number, output_number", [(2,4), (4,17)])
def test_calculateSqaureOfNumber(input_number, output_number):
    result = calculateSquareOfNumber(input_number)
    assert result == output_number