# Zadanie 12-5.1 - Suma liczb przez reduce
# Co robi: liczy sumę liczb 1..5 funkcją reduce. Najpierw ze zwykłą funkcją add,
#          a potem - zgodnie z poleceniem - z funkcją anonimową (lambda). Oba wyniki: 15.

from functools import reduce                 # reduce trzeba zaimportować z modułu functools

numbers = [1, 2, 3, 4, 5]


def add(x, y):
    return x + y


result = reduce(add, numbers)                # wersja z zadania: zwykła funkcja
print(result)

result = reduce(lambda x, y: x + y, numbers)   # wersja po zmianie: lambda
print(result)
# reduce działa tak: ((((1 + 2) + 3) + 4) + 5) - łączy wszystko w JEDEN wynik
