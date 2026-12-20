# Deep Apply

[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/deep-apply?color=blue)](https://pypi.python.org/pypi/deep-apply)
[![PyPI](https://img.shields.io/pypi/v/deep-apply?color=blue)](https://pypi.python.org/pypi/deep-apply)
[![PyPI - License](https://img.shields.io/pypi/l/deep-apply)](https://pypi.python.org/pypi/deep-apply)

[![tests](https://github.com/zaironjacobs/deep-apply/actions/workflows/test.yml/badge.svg)](https://github.com/zaironjacobs/deep-apply/actions/workflows/test.yml)

Deep traverse through an object and apply a function on its values.

Supports the following objects to traverse through:

* Dictionaries
* Lists
* Sets
* Tuples
* Pydantic models

## 1. Install

```bash
pip install deep-apply
```

## 2. How to use

```python
import deep_apply


# 1. Define callback function
def to_upper(value, **kwargs):
    """
    To uppercase.
    """

    if not isinstance(value, str):
        return value

    return value.upper()


# 2. Data
data = [
    {
        "id": "pZnZMffPCpJx",
        "name": "John Doe",
        "hobbies": {
            "sport": ["football", "tennis"],
            "music": ["singing", "guitar", "piano"],
        },
    }
]

# 3. Apply
data = deep_apply.apply(data=data, func=to_upper)
print(data)
```

```text
[
    {
        "id": "PZNZMFFPCPJX",
        "name": "JOHN DOE",
        "hobbies": {
            "sport": ["FOOTBALL", "TENNIS"],
            "music": ["SINGING", "GUITAR", "PIANO"]
        }
    }
]
```
