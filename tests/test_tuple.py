from pydantic import BaseModel

from deep_apply import apply


def my_func(value: str, **_kwargs):
    return value.upper()


tuple_test: tuple[str, str] = ("John Doe", "Jane Doe")


def test_tuple():
    data = tuple_test
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data[0], data[1])
    expected = ("JOHN DOE", "JANE DOE")

    assert actual == expected


def test_tuple_in_pydantic():
    class Person(BaseModel):
        nicknames: tuple[str, str]

    person = Person(nicknames=("Johnnie", "Jo"))

    data = person
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data.nicknames[0], data.nicknames[1])
    expected = ("JOHNNIE", "JO")

    assert actual == expected


def test_tuple_in_dict():
    data = {"person": tuple_test}
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data["person"][0], data["person"][1])
    expected = ("JOHN DOE", "JANE DOE")

    assert actual == expected


def test_tuple_in_list():
    data = [tuple_test]
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data[0][0], data[0][1])
    expected = ("JOHN DOE", "JANE DOE")

    assert actual == expected


def test_tuple_in_tuple():
    data = (tuple_test, "dummy_data")
    data = apply(
        data=data,
        func=my_func,
    )

    actual = (data[0][0], data[0][1])
    expected = ("JOHN DOE", "JANE DOE")

    assert actual == expected
