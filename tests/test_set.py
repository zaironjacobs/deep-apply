from pydantic import BaseModel

from deep_apply import apply


def my_func(value: str, **_kwargs):
    return value.upper()


set_test: set[str] = {"John Doe"}


def test_set():
    data = set_test
    data = apply(
        data=data,
        func=my_func,
    )

    actual = data.pop()
    expected = "JOHN DOE"

    assert actual == expected


def test_set_in_pydantic():
    class Person(BaseModel):
        nicknames: set[str]

    pydantic = Person(nicknames={"Johnnie"})

    data = pydantic
    data = apply(
        data=data,
        func=my_func,
    )

    actual = data.nicknames.pop()
    expected = "JOHNNIE"

    assert actual == expected


def test_set_in_dict():
    data = {"person": set_test}
    data = apply(
        data=data,
        func=my_func,
    )

    actual = data["person"].pop()
    expected = "JOHN DOE"

    assert actual == expected


def test_set_in_list():
    data = [set_test]
    data = apply(
        data=data,
        func=my_func,
    )

    actual = data[0].pop()
    expected = "JOHN DOE"

    assert actual == expected


def test_set_in_tuple():
    data = (set_test, "dummy_data")
    data = apply(
        data=data,
        func=my_func,
    )

    actual = data[0].pop()
    expected = "JOHN DOE"

    assert actual == expected
