import unittest
from calculator import Calculator
from operations import Add, Divide, Multiply, Subtract


class TestOperations(unittest.TestCase):

    def test_add(self):
        self.assertEqual(Add().execute(5, 3), 8)
        self.assertEqual(Add().execute(-2, 2), 0)

    def test_subtract(self):
        self.assertEqual(Subtract().execute(10, 4), 6)
        self.assertEqual(Subtract().execute(3, 7), -4)

    def test_multiply(self):
        self.assertEqual(Multiply().execute(6, 7), 42)
        self.assertEqual(Multiply().execute(5, 0), 0)

    def test_divide(self):
        self.assertEqual(Divide().execute(20, 4), 5)
        with self.assertRaises(ZeroDivisionError):
            Divide().execute(10, 0)


class TestCalculatorEngine(unittest.TestCase):

    def setUp(self):
        self.calc = Calculator()

    def test_basic_addition(self):
        self.calc.input_digit("1")
        self.calc.input_digit("2")
        self.calc.set_operator("+")
        self.calc.input_digit("8")
        self.calc.calculate()
        self.assertEqual(self.calc.get_display(), "20")

    def test_chained_operations(self):
        # 5 + 3 * 2 -> (5 + 3) = 8, then * 2 = 16
        self.calc.input_digit("5")
        self.calc.set_operator("+")
        self.calc.input_digit("3")
        self.calc.set_operator("*")
        self.assertEqual(self.calc.get_display(), "8")
        self.calc.input_digit("2")
        self.calc.calculate()
        self.assertEqual(self.calc.get_display(), "16")

    def test_consecutive_operators(self):
        # Pressing + then - should replace + with -
        self.calc.input_digit("9")
        self.calc.set_operator("+")
        self.calc.set_operator("-")
        self.calc.input_digit("4")
        self.calc.calculate()
        self.assertEqual(self.calc.get_display(), "5")

    def test_division_by_zero_edge_case(self):
        self.calc.input_digit("9")
        self.calc.set_operator("/")
        self.calc.input_digit("0")
        self.calc.calculate()
        self.assertEqual(self.calc.get_display(), "Error: Div by 0")
        # Typing after error resets calculator cleanly
        self.calc.input_digit("7")
        self.assertEqual(self.calc.get_display(), "7")

    def test_multiple_decimals_edge_case(self):
        self.calc.input_digit("3")
        self.calc.input_decimal()
        self.calc.input_digit("1")
        self.calc.input_decimal()  # Should be ignored
        self.calc.input_digit("4")
        self.assertEqual(self.calc.get_display(), "3.14")

    def test_backspace_and_clear(self):
        self.calc.input_digit("4")
        self.calc.input_digit("5")
        self.calc.backspace()
        self.assertEqual(self.calc.get_display(), "4")
        self.calc.backspace()
        self.assertEqual(self.calc.get_display(), "0")


if __name__ == "__main__":
    unittest.main()