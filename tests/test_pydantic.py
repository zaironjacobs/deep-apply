from pydantic import BaseModel

from deep_apply import apply


def my_func(value: str, **_kwargs):
    return value.upper()


class Person(BaseModel):
    first_name: str
    last_name: str


class Child(Person):
    pass


class Parent(Person):
    child: Child = Child(first_name="Jane", last_name="Doe")


parent = Parent(first_name="John", last_name="Doe")


def test_pydantic():
    data = parent
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data.first_name, data.last_name)
    expected = ("JOHN", "DOE")

    assert actual == expected


def test_pydantic_in_pydantic():
    data = parent
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data.child.first_name, data.child.last_name)
    expected = ("JANE", "DOE")

    assert actual == expected


def test_pydantic_in_dict():
    data = {"person": parent}
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data["person"].first_name, data["person"].last_name)
    expected = ("JOHN", "DOE")

    assert actual == expected


def test_pydantic_in_list():
    data = [parent]
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data[0].first_name, data[0].last_name)
    expected = ("JOHN", "DOE")

    assert actual == expected


def test_pydantic_in_tuple():
    data = (parent, "dummy_data")
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data[0].first_name, data[0].last_name)
    expected = ("JOHN", "DOE")

    assert actual == expected
