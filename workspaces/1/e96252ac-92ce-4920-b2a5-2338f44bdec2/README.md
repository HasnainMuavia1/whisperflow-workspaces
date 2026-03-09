# Swap Numbers Utility

A tiny Python package that provides functions to swap two numbers and a command‑line interface.

## Installation

```bash
pip install .
```

*(If you add a `setup.py` or `pyproject.toml` later.)*

## Usage

### As a library

```python
from swap_numbers.swap import swap

a, b = 5, 10
print(swap(a, b))  # (10, 5)
```

### From the command line

```bash
python -m swap_numbers 5 10
```

Output:
```
Original: 5.0, 10.0
Swapped: 10.0, 5.0
```

## Running Tests

```bash
pytest
```

## License

MIT License