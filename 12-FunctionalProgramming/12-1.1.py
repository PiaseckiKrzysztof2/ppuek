# Zadanie 12-1.1 - Średnia dwóch liczb (zwykła funkcja)
# Co robi: wczytuje dwie liczby całkowite z klawiatury i zwykłą funkcją def
#          liczy ich średnią arytmetyczną. Porównaj z 12-1.2, gdzie to samo robi lambda.


def mean(x, y):
    return (x + y) / 2


n1 = int(input('Enter first integer number: '))     # int - napis z input zamieniamy na liczbę
n2 = int(input('Enter second integer number: '))

result = mean(n1, n2)
print(f'The arithmetic mean of the numbers {n1} and {n2} is {result}')
