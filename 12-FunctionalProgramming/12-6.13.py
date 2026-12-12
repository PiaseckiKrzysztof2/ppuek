# Zadanie 12-6.13 - Wykres medali (matplotlib)
# Co robi: map-em robi listę krajów i listę łącznej liczby medali każdego kraju,
#          a potem rysuje z nich wykres słupkowy z tytułem i opisami osi.
#          Wymaga biblioteki matplotlib: py -m pip install matplotlib

import matplotlib.pyplot as plt

medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}]

countries = list(map(lambda c: c["country"], medals))
totals = list(map(lambda c: c["gold"] + c["silver"] + c["bronze"], medals))   # suma medali kraju

plt.bar(countries, totals)
plt.title('Total number of medals won by each country')
plt.xlabel('Country')
plt.ylabel('Number of medals')
plt.show()
