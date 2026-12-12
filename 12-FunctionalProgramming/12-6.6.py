# Zadanie 12-6.6 - Nazwiska wielkimi literami (map)
# Co robi: każdego pracownika (krotka nazwisko, imię) zamienia za pomocą map i lambdy
#          na napis "NAZWISKO, Imię", np. "SMITH, Lucy", i wypisuje listę.

employees = [("Smith", "Lucy"), ("Jones", "Janet"), ("Lee", "Jerry"),
             ("Jackson", "Peter"), ("Johnson", "Rick"),
             ("Lewis", "Terry"), ("Clarke", "Robin")]

formatted = list(map(lambda e: f'{e[0].upper()}, {e[1]}', employees))   # e[0] nazwisko, e[1] imię; upper - wielkie litery

for employee in formatted:
    print(employee)
