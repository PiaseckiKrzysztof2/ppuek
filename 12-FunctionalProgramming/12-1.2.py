# Zadanie 12-1.2 - Średnia dwóch liczb (lambda)
# Co robi: to samo co 12-1.1, ale funkcja liczącą średnią jest zapisana jako lambda,
#          czyli krótka funkcja anonimowa w jednej linijce.

n1 = int(input('Enter first integer number: '))
n2 = int(input('Enter second integer number: '))

mean = lambda x, y: (x + y) / 2              # lambda parametry: wynik  (bez def i bez return)

result = mean(n1, n2)                        # wywołanie jak zwykłej funkcji
print(f"The arithmetic mean of the numbers {n1} and {n2} is {result}")
