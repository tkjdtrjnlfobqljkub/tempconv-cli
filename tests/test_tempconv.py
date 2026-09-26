import contextlib
import io
import unittest

from src.tempconv import ConversionError, Temperature, main, parse_temperature


class TemperatureConversionTests(unittest.TestCase):
    def test_freezing_point(self):
        self.assertEqual(Temperature(0, 'C').to('F').formatted(), '32.00F')

    def test_boiling_point(self):
        self.assertEqual(Temperature(100, 'C').to('F').formatted(), '212.00F')

    def test_kelvin_round_trip(self):
        self.assertEqual(Temperature(300, 'K').to('C').to('K').formatted(1), '300.0K')

    def test_absolute_zero_guard(self):
        with self.assertRaises(ConversionError):
            Temperature(-1, 'K')

    def test_below_fahrenheit_absolute_zero(self):
        with self.assertRaises(ConversionError):
            Temperature(-459.68, 'F')


class ParsingTests(unittest.TestCase):
    def test_spaced_and_lowercase(self):
        parsed = parse_temperature(' 21 c ')
        self.assertEqual(parsed.unit, 'C')
        self.assertAlmostEqual(parsed.value, 21.0)

    def test_leading_decimal(self):
        self.assertAlmostEqual(parse_temperature('.5K').value, 0.5)

    def test_invalid_token(self):
        with self.assertRaises(ConversionError):
            parse_temperature('21')


class CliTests(unittest.TestCase):
    def test_cli_prints_result(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = main(['21C', '--to', 'F'])
        self.assertEqual(code, 0)
        self.assertEqual(output.getvalue().strip(), '69.80F')


if __name__ == '__main__':
    unittest.main()
