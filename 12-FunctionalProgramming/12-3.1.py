# Zadanie 12-3.1 - Euro na złotówki (map)
# Co robi: zamienia każdą z 5 płatności w euro na złotówki (kurs 4.5) za pomocą map
#          i lambdy, a potem wypisuje kwoty w złotych.
#          (W przykładzie z treści część kwot jest UCIĘTA do 2 miejsc, np. 173.115 -> 173.11;
#          tu są ZAOKRĄGLONE, więc 3 kwoty wychodzą o 0.01 inaczej: 173.12, 18.32, 41.18.)

transactions_in_eur = [15.90, 38.47, 4.07, 132.70, 9.15]

transactions_in_pln = list(map(lambda x: x * 4.5, transactions_in_eur))   # map - wykonuje lambdę dla KAŻDEGO elementu

for amount in transactions_in_pln:
    print(f'{amount:.2f}')
