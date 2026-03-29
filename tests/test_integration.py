from calc import Calculator

class TestCalculatorIntegration:
    def test_full_addition_interaction(self):
        calc = Calculator()
        # Simulate: 5 + 3 =
        calc.add_digit('5')
        assert calc.get_display() == '5'
        calc.set_operation('+')
        assert calc.get_display() == '5'  # previous value
        calc.add_digit('3')
        assert calc.get_display() == '3'
        calc.calculate()
        assert calc.get_display() == '8'

    def test_clear_after_calculation(self):
        calc = Calculator()
        # Simulate: 10 - 4 = then C
        calc.add_digit('1')
        calc.add_digit('0')
        calc.set_operation('-')
        calc.add_digit('4')
        calc.calculate()
        assert calc.get_display() == '6'
        calc.clear()
        assert calc.get_display() == '0'