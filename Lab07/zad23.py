def zlicz_posortowana_for(lista, x):
    rowne = 0
    mniejsze = 0
    wieksze = 0
    for element in lista:
        if element == x:
            rowne += 1
        elif element < x:
            mniejsze += 1
        else:
            wieksze += 1
    print("Równe:", rowne, "Mniejsze:", mniejsze, "Większe:", wieksze)

def zlicz_posortowana_while(lista, x):
    rowne = 0
    mniejsze = 0
    wieksze = 0
    i = 0
    while i < len(lista):
        if lista[i] == x:
            rowne += 1
        elif lista[i] < x:
            mniejsze += 1
        else:
            wieksze += 1
        i += 1
    print("Równe:", rowne, "Mniejsze:", mniejsze, "Większe:", wieksze)

zlicz_posortowana_for([1, 2, 5, 5, 5, 8, 9], 5)
zlicz_posortowana_while([1, 2, 5, 5, 5, 8, 9], 5)
