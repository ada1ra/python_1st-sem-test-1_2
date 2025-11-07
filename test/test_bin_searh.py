from src.bin_search import bin_search


def test_middle():
    assert bin_search([1, 2, 3, 4, 5], 4) == 3


def test_start():
    assert bin_search([1, 2, 3, 4], 2) == 1


def test_not_in_list():
    assert bin_search([1, 2, 3, 4], 5) == -1

def test_empty_list():
    assert bin_search([], 5) == -1

def test_one_element_in():
    assert bin_search([5], 5) == 0

def test_one_element_not_in():
    assert bin_search([5], 6) == -1

def test_two_element():
    assert bin_search([1, 2], 1) == 0

def double_element():
    result = bin_search([1, 2, 2, 3], 2)
    assert result in [1, 2] # любой подходящий индекс
