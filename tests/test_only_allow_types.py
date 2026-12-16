from pydantic import BaseModel

from deep_apply import apply


def my_func(value: str, **_kwargs):
    return value.upper()


def test_only_allow_dict():
    data = {"first_name": "John", "last_name": "Doe"}
    data = apply(data=data, func=my_func, allowed_types=["dict"])

    actual = (data["first_name"], data["last_name"])
    expected = ("JOHN", "DOE")

    assert actual == expected


def test_only_allow_list():
    data = ["John Doe"]
    data = apply(data=data, func=my_func, allowed_types=["list"])

    actual = data[0]
    expected = "JOHN DOE"

    assert actual == expected


def test_only_allow_set():
    data = {"John Doe"}
    data = apply(data=data, func=my_func, allowed_types=["set"])

    actual = data.pop()
    expected = "JOHN DOE"

    assert actual == expected


def test_only_allow_tuple():
    data = ("John Doe", "Jane Doe")
    data = apply(data=data, func=my_func, allowed_types=["tuple"])

    actual = data[0]
    expected = "JOHN DOE"

    assert actual == expected


def test_only_allow_pydantic():
    class Person(BaseModel):
        first_name: str
        last_name: str

    data = Person(first_name="John", last_name="Doe")
    data = apply(data=data, func=my_func, allowed_types=["pydantic"])

    actual = (data.first_name, data.last_name)
    expected = ("JOHN", "DOE")

    assert actual == expected
