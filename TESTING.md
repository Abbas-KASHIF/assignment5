# Testing Strategy for Quick-Calc

## Testing Strategy

In this project, I focused on testing the core calculation logic and user interactions. I tested the mathematical operations (addition, subtraction, multiplication, division) including edge cases like division by zero, negative numbers, decimals, and large numbers. I did not test non-functional aspects such as performance, security, or UI aesthetics, as the assignment emphasizes functional testing and the testing pyramid's base layers.

The overall approach follows the testing pyramid: heavy emphasis on unit tests for individual functions, followed by integration tests for component interactions. This ensures a solid foundation of reliable code.

## Lecture Concepts

### The Testing Pyramid
Our test suite reflects the testing pyramid with a strong base of unit tests (8 tests) covering isolated functions, and fewer integration tests (2 tests) verifying end-to-end flows. This proportion ensures fast feedback and maintainability while catching interaction bugs.

### Black-box vs White-box Testing
For unit tests, I used white-box testing by examining the code structure to ensure all branches (e.g., division by zero) are covered. For integration tests, I employed black-box testing by simulating user inputs without knowledge of internal implementation, focusing on expected behavior.

### Functional vs Non-Functional Testing
All tests are functional, verifying that the calculator performs correct calculations and handles user interactions properly. Non-functional testing (e.g., load testing, usability) was intentionally omitted as it's beyond the scope of this assignment.

### Regression Testing
The comprehensive test suite serves as a regression safety net. By running `pytest` before each release, we can catch any unintended changes that break existing functionality, ensuring future updates maintain correctness.

## Test Results Summary

| Test Name | Type | Status |
|-----------|------|--------|
| test_addition | Unit | Pass |
| test_subtraction | Unit | Pass |
| test_multiplication | Unit | Pass |
| test_division | Unit | Pass |
| test_division_by_zero | Unit | Pass |
| test_negative_numbers | Unit | Pass |
| test_decimal_numbers | Unit | Pass |
| test_large_numbers | Unit | Pass |
| test_clear | Unit | Pass |
| test_full_addition_interaction | Integration | Pass |
| test_clear_after_calculation | Integration | Pass |