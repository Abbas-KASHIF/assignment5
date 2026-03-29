class Calculator:
    def __init__(self):
        self.result = 0.0
        self.current_input = ""
        self.operation = None
        self.previous_value = 0.0

    def add_digit(self, digit):
        self.current_input += str(digit)
        return self.current_input

    def set_operation(self, op):
        if self.current_input:
            self.previous_value = float(self.current_input)
            self.current_input = ""
        self.operation = op
        return self.previous_value

    def calculate(self):
        if self.current_input and self.operation:
            current_value = float(self.current_input)
            if self.operation == '+':
                self.result = self.previous_value + current_value
            elif self.operation == '-':
                self.result = self.previous_value - current_value
            elif self.operation == '*':
                self.result = self.previous_value * current_value
            elif self.operation == '/':
                if current_value == 0:
                    raise ValueError("Division by zero")
                self.result = self.previous_value / current_value
            self.current_input = str(self.result)
            self.operation = None
            return self.result
        return self.result

    def clear(self):
        self.result = 0.0
        self.current_input = ""
        self.operation = None
        self.previous_value = 0.0
        return "0"

    def get_display(self):
        return self.current_input if self.current_input else str(self.result)