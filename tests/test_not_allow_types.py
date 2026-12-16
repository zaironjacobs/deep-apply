from pydantic import BaseModel

from deep_apply import apply


def my_func(value: str, **_kwargs):
    return value.upper()


def test_not_allow_dict():
    data = {"first_name": "John", "last_name": "Doe"}
    data = apply(data=data, func=my_func, allowed_types=[])

    actual = (data["first_name"], data["last_name"])
    expected = ("John", "Doe")

    assert actual == expected


def test_not_allow_list():
    data = ["John Doe"]
    data = apply(data=data, func=my_func, allowed_types=[])

    actual = data[0]
    expected = "John Doe"

    assert actual == expected


def test_not_allow_set():
    data = {"John Doe"}
    data = apply(data=data, func=my_func, allowed_types=[])

    actual = data.pop()
    expected = "John Doe"

    assert actual == expected


def test_not_allow_tuple():
    data = ("John Doe", "Jane Doe")
    data = apply(data=data, func=my_func, allowed_types=[])

    actual = data[0]
    expected = "John Doe"

    assert actual == expected


def test_not_allow_pydantic():
    class Person(BaseModel):
        first_name: str
        last_name: str

    data = Person(first_name="John", last_name="Doe")
    data = apply(data=data, func=my_func, allowed_types=[])

    actual = (data.first_name, data.last_name)
    expected = ("John", "Doe")

    assert actual == expected
