from zad2 import szukaj_w_posortowanej


def test_szukaj_w_posortowanej():
    tab = [1, 3, 5, 7, 9, 12]
    assert szukaj_w_posortowanej(tab, 5) == True
    assert szukaj_w_posortowanej(tab, 4) == False
    assert szukaj_w_posortowanej([], 1) == False
