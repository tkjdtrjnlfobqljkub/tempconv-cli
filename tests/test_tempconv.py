import contextlib
import io
import unittest

from src.tempconv import Temperature, main


class TemperatureConversionTests(unittest.TestCase):
    def test_freezing_point(self):
        self.assertEqual(Temperature(0, 'C').to('F').formatted(), '32.00F')

    def test_boiling_point(self):
        self.assertEqual(Temperature(100, 'C').to('F').formatted(), '212.00F')

    def test_kelvin_round_trip(self):
        self.assertEqual(Temperature(300, 'K').to('C').to('K').formatted(1), '300.0K')


class CliTests(unittest.TestCase):
    def test_cli_prints_result(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = main(['21C', '--to', 'F'])
        self.assertEqual(code, 0)
        self.assertEqual(output.getvalue().strip(), '69.80F')


if __name__ == '__main__':
    unittest.main()
