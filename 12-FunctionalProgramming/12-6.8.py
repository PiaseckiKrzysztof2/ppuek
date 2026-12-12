# Zadanie 12-6.8 - Kto zdał przy różnych progach (filter + funkcja wyższego rzędu)
# Co robi: min_pts(limit) zwraca lambdę sprawdzającą, czy wynik >= limit. Program z jej
#          pomocą (i filter) wypisuje wyniki studentów, którzy zdali przy progach 70, 40 i 30.


def min_pts(limit):
    return lambda pts: pts >= limit          # funkcja ZWRACA inną funkcję (lambdę)


results = [37, 51, 44, 23, 78, 92, 39, 84, 83, 51]

for limit in [70, 40, 30]:
    passed = list(filter(min_pts(limit), results))   # min_pts(70) to gotowa funkcja-sprawdzacz dla filter
    print(f'Min {limit} pts: {passed}')
