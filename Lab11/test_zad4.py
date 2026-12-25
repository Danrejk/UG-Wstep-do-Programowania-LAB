from zad4 import sortuj_babelkowo


def test_sortuj_babelkowo():
    assert sortuj_babelkowo([5, 1, 4, 2, 8]) == [1, 2, 4, 5, 8]
    assert sortuj_babelkowo([1, 2, 3]) == [1, 2, 3]
    assert sortuj_babelkowo([]) == []
