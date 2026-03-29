import pytest
from calc import Calculator

class TestCalculator:
    def test_addition(self):
        calc = Calculator()
        calc.add_digit('5')
        calc.set_operation('+')
        calc.add_digit('3')
        result = calc.calculate()
        assert result == 8.0

    def test_subtraction(self):
        calc = Calculator()
        calc.add_digit('10')
        calc.set_operation('-')
        calc.add_digit('4')
        result = calc.calculate()
        assert result == 6.0

    def test_multiplication(self):
        calc = Calculator()
        calc.add_digit('6')
        calc.set_operation('*')
        calc.add_digit('7')
        result = calc.calculate()
        assert result == 42.0

    def test_division(self):
        calc = Calculator()
        calc.add_digit('10')
        calc.set_operation('/')
        calc.add_digit('2')
        result = calc.calculate()
        assert result == 5.0

    def test_division_by_zero(self):
        calc = Calculator()
        calc.add_digit('10')
        calc.set_operation('/')
        calc.add_digit('0')
        with pytest.raises(ValueError, match="Division by zero"):
            calc.calculate()

    def test_negative_numbers(self):
        calc = Calculator()
        calc.add_digit('-5')
        calc.set_operation('+')
        calc.add_digit('3')
        result = calc.calculate()
        assert result == -2.0

    def test_decimal_numbers(self):
        calc = Calculator()
        calc.add_digit('5.5')
        calc.set_operation('*')
        calc.add_digit('2')
        result = calc.calculate()
        assert result == 11.0

    def test_large_numbers(self):
        calc = Calculator()
        calc.add_digit('1000000')
        calc.set_operation('+')
        calc.add_digit('2000000')
        result = calc.calculate()
        assert result == 3000000.0

    def test_clear(self):
        calc = Calculator()
        calc.add_digit('5')
        calc.clear()
        assert calc.get_display() == "0"
        assert calc.result == 0.0