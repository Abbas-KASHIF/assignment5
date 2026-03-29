import tkinter as tk
from calc import Calculator

class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Quick-Calc")
        self.calc = Calculator()

        self.display = tk.Entry(root, font=('Arial', 24), justify='right')
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        self.update_display()

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('+', 4, 3),
        ]

        for text, row, col in buttons:
            button = tk.Button(root, text=text, font=('Arial', 18), command=lambda t=text: self.on_button_click(t))
            button.grid(row=row, column=col, padx=5, pady=5, sticky='nsew')

        for i in range(5):
            root.grid_rowconfigure(i, weight=1)
        for j in range(4):
            root.grid_columnconfigure(j, weight=1)

    def on_button_click(self, text):
        if text.isdigit():
            self.calc.add_digit(text)
        elif text in ['+', '-', '*', '/']:
            self.calc.set_operation(text)
        elif text == '=':
            try:
                self.calc.calculate()
            except ValueError as e:
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")
                return
        elif text == 'C':
            self.calc.clear()
        self.update_display()

    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.calc.get_display())

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorGUI(root)
    root.mainloop()