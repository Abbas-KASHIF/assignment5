# Quick-Calc

Quick-Calc is a simple calculator application built with Python and Tkinter. It supports basic arithmetic operations: addition, subtraction, multiplication, and division. The application features a graphical user interface for easy interaction and includes comprehensive unit and integration tests to ensure reliability.

## Setup Instructions

1. Ensure you have Python 3.6 or higher installed.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the application:
   ```
   python main.py
   ```

## How to Run Tests

To run the test suite, use the following command:
```
pytest
```

This will execute all unit and integration tests located in the `tests/` directory.

## Testing Framework Research

For this project, I chose pytest as the testing framework over Python's built-in unittest module.

### Pytest vs Unittest

**Pytest Pros:**
- More concise and readable test code with less boilerplate
- Powerful fixtures for test setup and teardown
- Better error reporting and debugging information
- Extensive plugin ecosystem for additional features
- Supports parameterized tests easily
- Can run unittest tests as well

**Unittest Pros:**
- Part of Python's standard library, no additional installation needed
- Familiar object-oriented structure for test classes
- Integrates well with IDEs that have built-in unittest support
- More explicit test structure

**Why I chose Pytest:**
Pytest's simplicity and powerful features make it ideal for this project. The ability to write tests with minimal code and its excellent error messages help in maintaining and debugging the test suite. For a small project like Quick-Calc, pytest's flexibility outweighs unittest's built-in nature, especially since pytest is widely adopted in the Python community.