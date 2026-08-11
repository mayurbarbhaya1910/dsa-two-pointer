from src.two_pointer import (
    two_sum_sorted, remove_duplicates, is_palindrome,
    container_with_most_water, three_sum
)


def test_two_sum_found():
    assert two_sum_sorted([2, 7, 11, 15], 9) == (0, 1)

def test_two_sum_not_found():
    assert two_sum_sorted([1, 2, 3], 10) is None

def test_two_sum_negative():
    assert two_sum_sorted([-3, -1, 0, 2], -1) == (0, 3)

def test_remove_duplicates():
    arr = [1, 1, 2, 3, 3]
    count = remove_duplicates(arr)
    assert count == 3
    assert arr[:3] == [1, 2, 3]

def test_remove_duplicates_empty():
    assert remove_duplicates([]) == 0

def test_palindrome_true():
    assert is_palindrome("racecar") is True

def test_palindrome_false():
    assert is_palindrome("hello") is False

def test_palindrome_case_insensitive():
    assert is_palindrome("Madam") is True

def test_palindrome_single():
    assert is_palindrome("a") is True

def test_container_with_most_water():
    assert container_with_most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49

def test_container_two_bars():
    assert container_with_most_water([3, 5]) == 3

def test_three_sum():
    result = three_sum([-1, 0, 1, 2, -1, -4])
    assert [-1, -1, 2] in result
    assert [-1, 0, 1] in result

def test_three_sum_no_result():
    assert three_sum([1, 2, 3]) == []
