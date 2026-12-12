# Zadanie 12-5.2 - Suma liczb parzystych (filter + reduce)
# Co robi: najpierw filter wybiera liczby parzyste (2, 4, 6), potem reduce je sumuje: 12.

from functools import reduce

numbers = [2, 4, 6, 3, 7, 5]

even_numbers = list(filter(lambda n: n % 2 == 0, numbers))   # krok 1: tylko parzyste
total = reduce(lambda x, y: x + y, even_numbers)             # krok 2: suma

print('Numbers:', numbers)
print('Even numbers:', even_numbers)
print('Sum of even numbers:', total)
