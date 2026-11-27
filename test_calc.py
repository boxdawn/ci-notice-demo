from calc import add, total


def test_add():
    assert add(2, 3) == 5


def test_total():
    assert total([1.5, 2.5]) == 4.0
