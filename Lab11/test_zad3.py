from zad3 import sortuj_wybor_max


def test_sortuj_wybor_max():
    tab = [5, -2, 9, 1, 5, 0]
    assert sortuj_wybor_max(tab) == sorted(tab)
    assert sortuj_wybor_max([]) == sorted([])
    assert sortuj_wybor_max([3]) == sorted([3])
