import contextlib
import io
import unittest

from src.tempconv import main


class CliValidationTests(unittest.TestCase):
    def test_precision_above_nine_exits(self):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as caught:
            main(['21C', '--to', 'F', '--precision', '10'])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn('between 0 and 9', stderr.getvalue())

    def test_precision_below_zero_exits(self):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as caught:
            main(['21C', '--to', 'F', '--precision', '-1'])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn('between 0 and 9', stderr.getvalue())

    def test_invalid_temperature_exits(self):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as caught:
            main(['21', '--to', 'F'])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn('invalid temperature', stderr.getvalue())


if __name__ == '__main__':
    unittest.main()
