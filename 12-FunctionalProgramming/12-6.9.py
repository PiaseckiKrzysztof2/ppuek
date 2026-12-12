# Zadanie 12-6.9 - Miasta z dodatnią temperaturą (filter)
# Co robi: ze słownika miasto: temperatura wybiera (filter + lambda) miasta,
#          w których było powyżej zera: Krakow, Sopot, Opole.

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

positive = list(filter(lambda city: temperatures[city] > 0, temperatures))   # pętla po słowniku daje KLUCZE (miasta)

print('Cities with positive temperatures:', ' '.join(positive))
