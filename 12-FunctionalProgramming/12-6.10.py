# Zadanie 12-6.10 - Wykres słupkowy temperatur (matplotlib)
# Co robi: z słownika miasto: temperatura robi map-em dwie listy (miasta i temperatury)
#          i rysuje z nich wykres słupkowy z tytułem i opisami osi.
#          Wymaga biblioteki matplotlib: py -m pip install matplotlib

import matplotlib.pyplot as plt

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

cities = list(map(lambda item: item[0], temperatures.items()))   # items() - pary (miasto, temp.); [0] - miasto
values = list(map(lambda item: item[1], temperatures.items()))   # [1] - temperatura

plt.bar(cities, values)                      # bar - wykres słupkowy
plt.title('Temperatures recorded in cities')
plt.xlabel('City')
plt.ylabel('Temperature [°C]')
plt.show()
