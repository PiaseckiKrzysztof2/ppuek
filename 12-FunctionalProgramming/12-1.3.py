# Zadanie 12-1.3 - Zamiana m/s na km/h (zwykła funkcja)
# Co robi: funkcja ms_to_kmh zamienia prędkość z metrów na sekundę na kilometry na godzinę
#          (mnoży przez 3.6). Wypisuje 10 m/s = 36 km/h i 35 m/s = 126 km/h.


def ms_to_kmh(ms):
    return ms * 3.6                          # 1 m/s = 3.6 km/h


for speed in [10, 35]:
    print(f'{speed} m/s = {ms_to_kmh(speed):g} km/h')    # :g - bez zbędnego .0
