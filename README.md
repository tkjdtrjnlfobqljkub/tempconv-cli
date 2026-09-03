# tempconv-cli

A small command-line utility for converting temperatures between Celsius, Fahrenheit, and Kelvin. The implementation uses a frozen dataclass and validates inputs against absolute zero.

## Quick start

```sh
python -m src.tempconv "21C" --to F
```

Expected output:

```text
69.80F
```

## Flags and arguments

| Argument / flag | Required | Description |
| --- | --- | --- |
| `temperature` | yes | Numeric value with unit suffix: `C`, `F`, or `K`. Spaces are allowed. |
| `--to` | yes | Target unit: `C`, `F`, or `K`. Case-insensitive. |
| `--precision` | no | Decimal places from 0 to 9. Default: `2`. |
| `--help` | no | Show argument reference and exit. |

## Input grammar

Accepted forms include `21C`, `21 C`, `-40f`, and `273.15K`. The parser rejects text without a unit and values below absolute zero for the supplied unit.

## Examples

```sh
python -m src.tempconv "98.6F" --to C --precision 1
# 37.0C

python -m src.tempconv "0K" --to F --precision 2
# -459.67F
```

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Conversion completed and result printed. |
| `2` | Argument parsing or validation error. |

## Tests

```sh
python -m unittest discover -s tests -v
```

## Notes

The model stores the original unit and rounds only when formatting the final result. Internally, conversions pass through Kelvin; this keeps the three-unit mapping explicit and avoids duplicated formulas. The module depends only on the Python standard library.
