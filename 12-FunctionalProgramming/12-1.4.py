# Zadanie 12-1.4 - Zamiana m/s na km/h (lambda)
# Co robi: to samo co 12-1.3, ale ms_to_kmh jest funkcją anonimową (lambda).

ms_to_kmh = lambda ms: ms * 3.6              # lambda zapisana w zmiennej, żeby móc ją wywołać po nazwie

for speed in [10, 35]:
    print(f'{speed} m/s = {ms_to_kmh(speed):g} km/h')
