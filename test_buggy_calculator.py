import pytest

from buggy_calculator import add, average, divide, get_middle_item, is_even, main


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(4, 3, 7), (-4, 3, -1), (0, 5, 5), (1.5, 2.5, 4.0)],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(10, 2, 5), (-9, 3, -3), (7, 2, 3.5)],
)
def test_divide(a, b, expected):
    assert divide(a, b) == expected


@pytest.mark.parametrize("divisor", [0, 0.0, -0.0])
def test_divide_by_zero_raises(divisor):
    with pytest.raises(ZeroDivisionError, match="zero"):
        divide(10, divisor)


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [([2, 4, 6], 4), ([9], 9), ([-2, 0, 2], 0)],
)
def test_average(numbers, expected):
    assert average(numbers) == expected


def test_average_of_empty_list_raises():
    with pytest.raises(ValueError, match="empty list"):
        average([])


@pytest.mark.parametrize(
    ("number", "expected"),
    [(8, True), (7, False), (0, True), (-4, True), (-3, False)],
)
def test_is_even(number, expected):
    assert is_even(number) is expected


@pytest.mark.parametrize(
    ("items", "expected"),
    [(["a", "b", "c"], "b"), (["a", "b", "c", "d"], "c"), ([42], 42)],
)
def test_get_middle_item(items, expected):
    assert get_middle_item(items) == expected


def test_get_middle_item_of_empty_list_raises():
    with pytest.raises(ValueError, match="empty list"):
        get_middle_item([])


def test_main(capsys):
    main()

    assert capsys.readouterr().out == (
        "Calculator demo\n"
        "add(4, 3) = 7\n"
        "divide(10, 2) = 5.0\n"
        "average([2, 4, 6]) = 4.0\n"
        "is_even(8) = True\n"
        "middle of ['a', 'b', 'c'] = b\n"
    )
