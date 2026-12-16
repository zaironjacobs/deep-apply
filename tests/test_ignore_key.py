from pydantic import BaseModel

from deep_apply import apply


def my_func(value: str, **kwargs):
    key = kwargs["key"]

    if key == "id":
        return value

    return value.upper()


class Person(BaseModel):
    id: str
    first_name: str
    last_name: str


class Child(Person):
    pass


class Parent(Person):
    child: Child = Child(id="123abc", first_name="Jane", last_name="Doe")


parent = Parent(id="456def", first_name="John", last_name="Doe")


def test_ignore_key():
    data = parent
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data.id, data.child.id)
    expected = ("456def", "123abc")

    assert actual == expected
