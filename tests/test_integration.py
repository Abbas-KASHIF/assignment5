import tkinter as tk
from gui import CalculatorGUI

class TestCalculatorIntegration:
    def test_full_addition_interaction(self):
        root = tk.Tk()
        app = CalculatorGUI(root)
        # Simulate: 5 + 3 =
        app.on_button_click('5')
        assert app.calc.get_display() == '5'
        app.on_button_click('+')
        assert app.calc.get_display() == '5'  # previous value
        app.on_button_click('3')
        assert app.calc.get_display() == '3'
        app.on_button_click('=')
        assert app.calc.get_display() == '8.0'
        root.destroy()

    def test_clear_after_calculation(self):
        root = tk.Tk()
        app = CalculatorGUI(root)
        # Simulate: 10 - 4 = then C
        app.on_button_click('1')
        app.on_button_click('0')
        app.on_button_click('-')
        app.on_button_click('4')
        app.on_button_click('=')
        assert app.calc.get_display() == '6.0'
        app.on_button_click('C')
        assert app.calc.get_display() == '0'
        root.destroy()