# Zadanie 12-6.11 - Wyniki między 50 a 70 punktów (filter)
# Co robi: z listy słowników z wynikami testu wybiera (filter + lambda) studentów,
#          którzy mają od 50 do 70 punktów: Anna 63 i Barbara 52.

test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52}]

selected = list(filter(lambda s: 50 <= s["result"] <= 70, test_results))   # każdy element to słownik

for student in selected:
    print(f'{student["name"]}: {student["result"]} pts')
