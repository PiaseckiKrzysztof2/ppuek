# Zadanie 12-2.2 - Sortowanie imion według długości
# Co robi: sortuje listę imion od najkrótszego do najdłuższego. Funkcji sorted podajemy
#          lambdę jako klucz (key), czyli mówimy jej, WEDŁUG CZEGO ma sortować.

names = ['James', 'Emily', 'William', 'Olivia', 'Benjamin', 'Sophia', 'Henry']

print('Unsorted list:')
print(names)

sorted_names = sorted(names, key=lambda name: len(name))   # key - funkcja, której wynik jest porównywany (tu: długość)

print('Sorted list:')
for name in sorted_names:
    print(name)
