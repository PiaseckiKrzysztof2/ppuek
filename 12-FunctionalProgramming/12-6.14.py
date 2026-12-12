# Zadanie 12-6.14 - Źle napełnione butelki (filter + funkcja wyższego rzędu)
# Co robi: butelka 500 ml może mieć 2% odchyłki (490-510 ml). Funkcja wyższego rzędu
#          out_of_tolerance zwraca lambdę, która sprawdza, czy butelka jest źle napełniona.
#          filter wybiera złe butelki (512, 511, 476), a program liczy ich procent: 30%.


def out_of_tolerance(capacity, tolerance_percent):
    max_difference = capacity * tolerance_percent / 100        # 2% z 500 = 10 ml
    return lambda volume: abs(volume - capacity) > max_difference   # abs - odchyłka bez znaku (w górę lub w dół)


capacity = 500
tolerance = 2
bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]

incorrect = list(filter(out_of_tolerance(capacity, tolerance), bottles))
percent = len(incorrect) / len(bottles) * 100

print(f'Bottle capacity:    {capacity}ml')
print(f'Filling tolerance:  {tolerance}%')
print(f'Filled bottles:     {",".join(map(str, bottles))}')
print(f'Incorrectly filled: {percent:g}%')
