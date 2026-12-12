# Zadanie 12-3.3 - Wartość towarów w magazynie (map + sum)
# Co robi: każdy produkt to krotka (ilość, cena). map z lambdą mnoży ilość przez cenę
#          dla każdego produktu, a sum dodaje wszystko: 423.35.

stock = [(20, 5.50), (15, 8.30), (37, 3.85), (4, 11.60)]

values = map(lambda product: product[0] * product[1], stock)   # product[0] - ilość, product[1] - cena
total = sum(values)                          # sum - suma wszystkich wartości

print('Products in stock:', stock)
print(f'Total value: {total:.2f}')
