import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI  # Import actual classes from main.py

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_integers(self):
        result = self.calculator.add(10, 20)
        self.assertEqual(result, 30)
        self.assertEqual(self.calculator.getResult(), 30)

    def test_add_zero_and_negative(self):
        result = self.calculator.add(0, -5)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

    def test_subtract_valid_difference(self):
        result = self.calculator.subtract(10, 5)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_subtract_negative_difference(self):
        result = self.calculator.subtract(5, 10)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

    def test_multiply_positive_integers(self):
        result = self.calculator.multiply(10, 5)
        self.assertEqual(result, 50)
        self.assertEqual(self.calculator.getResult(), 50)

    def test_multiply_zero_and_negative(self):
        result = self.calculator.multiply(0, -7)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_valid_integers(self):
        result = self.calculator.divide(10, 2)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_zero_numerator(self):
        result = self.calculator.divide(0, 5)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10, 0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")
        self.assertEqual(self.calculator.getResult(), 0.0)  # Result should not be altered

    def test_get_result(self):
        self.calculator.result = 42.0
        self.assertEqual(self.calculator.getResult(), 42.0)

    def test_clear(self):
        self.calculator.result = 10.0
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_operation_via_ui(self, stdout_mock, input_mock):
        self.ui.start()
        expected_output = "10.0 + 5.0 = 15.0"
        self.assertIn(expected_output, stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 15.0)
    
    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtract_operation_via_ui(self, stdout_mock, input_mock):
        self.ui.start()
        expected_output = "10.0 - 5.0 = 5.00"
        self.assertIn(expected_output, stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiply_operation_via_ui(self, stdout_mock, input_mock):
        self.ui.start()
        expected_output = "10.0 * 5.0 = 50.00"
        self.assertIn(expected_output, stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 50.0)

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_operation_via_ui(self, stdout_mock, input_mock):
        self.ui.start()
        expected_output = "10.0 / 2.0 = 5.00"
        self.assertIn(expected_output, stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_by_zero_via_ui(self, stdout_mock, input_mock):
        self.ui.start()
        expected_output = "Error: Cannot divide by zero."
        self.assertIn(expected_output, stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)  # Result should not be altered

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation_via_ui(self, stdout_mock, input_mock):
        self.calculator.add(5, 5)
        self.ui.start()
        expected_output = "Calculator cleared. Result is now 0.0"
        self.assertIn(expected_output, stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_choice_via_ui(self, stdout_mock, input_mock):
        self.ui.start()
        expected_output = "Invalid choice. Please enter a number between 1 and 6."
        self.assertIn(expected_output, stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input_via_ui(self, stdout_mock, input_mock):
        self.ui.start()
        expected_output = "Invalid input. Please enter a valid floating-point number."
        self.assertIn(expected_output, stdout_mock.getvalue())

    def test_getNumberInput_valid_input(self):
        with patch('builtins.input', return_value='123.45'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 123.45)

    def test_getNumberInput_invalid_then_valid(self):
        with patch('builtins.input', side_effect=['abc', '123.45']):
            with patch('sys.stdout', new_callable=StringIO) as stdout_mock:
                result = self.ui.getNumberInput("Enter a number: ")
                self.assertEqual(result, 123.45)
                self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout_mock.getvalue())

if __name__ == '__main__':
    unittest.main()