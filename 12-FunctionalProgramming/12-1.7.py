# Zadanie 12-1.7 - Czy liczba jest parzysta (lambda)
# Co robi: funkcja anonimowa is_even zwraca True dla liczby parzystej i False dla nieparzystej.
#          Program sprawdza ją na kilku liczbach.

is_even = lambda number: number % 2 == 0     # wynik porównania to od razu True/False

for n in [4, 7, 0, -6, 15]:
    print(f'is_even({n}) -> {is_even(n)}')
