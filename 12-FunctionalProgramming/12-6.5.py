# Zadanie 12-6.5 - Liczby podzielne przez 2 i 3 (filter)
# Co robi: z liczb od 1 do 20 wybiera (filter + lambda) te, które dzielą się bez reszty
#          i przez 2, i przez 3: 6, 12, 18.

numbers = list(range(1, 21))

divisible = list(filter(lambda n: n % 2 == 0 and n % 3 == 0, numbers))   # and - oba warunki naraz

print('Divisible by 2 and 3:', divisible)
