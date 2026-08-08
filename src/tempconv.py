'''Temperature conversion utilities with an immutable dataclass model.'''
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from typing import Sequence

ABSOLUTE_ZERO = {
    'C': -273.15,
    'F': -459.67,
    'K': 0.0,
}

UNIT_NAMES = {
    'C': 'Celsius',
    'F': 'Fahrenheit',
    'K': 'Kelvin',
}

TOKEN_RE = re.compile(r'^\s*(?P<value>[+-]?(?:\d+(?:\.\d*)?|\.\d+))\s*(?P<unit>[cCfFkK])\s*$')


class ConversionError(ValueError):
    '''Raised when a temperature cannot be parsed or converted.'''


@dataclass(frozen=True)
class Temperature:
    '''A temperature value paired with a validated unit.'''

    value: float
    unit: str

    def __post_init__(self) -> None:
        unit = self.unit.upper()
        if unit not in UNIT_NAMES:
            raise ConversionError(f'unsupported unit: {self.unit}')
        object.__setattr__(self, 'unit', unit)
        if self.value < ABSOLUTE_ZERO[unit]:
            raise ConversionError(f'{self.value}{unit} is below absolute zero')

    def to(self, unit: str) -> 'Temperature':
        '''Return this temperature converted to the requested unit.'''
        target = unit.upper()
        if target not in UNIT_NAMES:
            raise ConversionError(f'unsupported unit: {unit}')
        if self.unit == 'C':
            kelvin = self.value + 273.15
        elif self.unit == 'F':
            kelvin = (self.value - 32.0) * 5.0 / 9.0 + 273.15
        else:
            kelvin = self.value
        if target == 'C':
            converted = kelvin - 273.15
        elif target == 'F':
            converted = (kelvin - 273.15) * 9.0 / 5.0 + 32.0
        else:
            converted = kelvin
        return Temperature(converted, target)

    def formatted(self, precision: int = 2) -> str:
        '''Format the value with a fixed number of decimals and a unit suffix.'''
        return f'{self.value:.{precision}f}{self.unit}'


def parse_temperature(text: str) -> Temperature:
    '''Parse a token such as 21C, 21 C, -40f, or 273.15K.'''
    match = TOKEN_RE.match(text)
    if match is None:
        raise ConversionError(f'invalid temperature: {text}')
    return Temperature(float(match.group('value')), match.group('unit'))


def build_parser() -> argparse.ArgumentParser:
    '''Create the command line parser for the tempconv entry point.'''
    parser = argparse.ArgumentParser(
        prog='tempconv',
        description='Convert temperatures between Celsius, Fahrenheit, and Kelvin.',
    )
    parser.add_argument('temperature', help='value with unit, for example 21C')
    parser.add_argument(
        '--to',
        required=True,
        type=str.upper,
        choices=('C', 'F', 'K'),
        help='target unit: C, F, or K',
    )
    parser.add_argument(
        '--precision',
        type=int,
        default=2,
        help='decimal places from 0 to 9 (default: 2)',
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    '''Run the command line interface and return a process exit code.'''
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.precision < 0 or args.precision > 9:
        parser.error('--precision must be between 0 and 9')
    try:
        source = parse_temperature(args.temperature)
        result = source.to(args.to)
    except ConversionError as exc:
        parser.error(str(exc))
    print(result.formatted(args.precision))
    return 0


if __name__ == '__main__':
    sys.exit(main())
