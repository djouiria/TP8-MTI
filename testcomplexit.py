import io
import unittest
from contextlib import redirect_stdout
from complexit import ComplexIt


class ComplexTestCase(unittest.TestCase):
    """Tests for `complexit.py`."""

    def test_addition(self):
        """Test complex addition"""
        a = ComplexIt(1, 2)
        b = ComplexIt(2, 2)
        c = ComplexIt(3, 4)
        self.assertEqual(a + b, c)
        self.assertNotEqual(a + b, 0)
        self.assertTrue(a + b == c)

    def test_addition_with_number(self):
        """a + 4.5 must equal a + ComplexIt(4.5, 0)"""
        a = ComplexIt(1, 5)
        self.assertEqual(a + 4.5, a + ComplexIt(4.5, 0))

    def test_subtraction(self):
        self.assertEqual(ComplexIt(5, 7) - ComplexIt(2, 3), ComplexIt(3, 4))

    def test_multiplication(self):
        self.assertEqual(ComplexIt(1, 2) * ComplexIt(3, 4), ComplexIt(-5, 10))

    def test_division(self):
        self.assertEqual(ComplexIt(4, 2) / ComplexIt(1, 1), ComplexIt(3, -1))

    def test_abs(self):
        self.assertEqual(abs(ComplexIt(3, 4)), 5.0)

    def test_negation(self):
        self.assertEqual(-ComplexIt(1, 5), ComplexIt(-1, -5))

    def test_equality(self):
        a, b = ComplexIt(1, 5), ComplexIt(3, 2)
        self.assertTrue(a == ComplexIt(1, 5))
        self.assertFalse(a == b)
        self.assertTrue(a != b)

    def test_str_repr(self):
        a = ComplexIt(1, 5)
        self.assertEqual(str(a), '(1, 5)')
        self.assertEqual(repr(a), 'ComplexIt(1, 5)')

    def test_illegal_comparison(self):
        a, b = ComplexIt(1, 5), ComplexIt(3, 2)
        buf = io.StringIO()
        with redirect_stdout(buf):
            result = a <= b
        self.assertIsNone(result)
        self.assertIn('illegal operation "<="', buf.getvalue())

    def test_power_not_implemented(self):
        with self.assertRaises(NotImplementedError):
            ComplexIt(1, 5) ** 2


if __name__ == '__main__':
    unittest.main()
