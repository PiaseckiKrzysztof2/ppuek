# Zadanie 12-2.1 - Funkcja zwracająca funkcję (min_pts)
# Co robi: min_pts(limit) to funkcja WYŻSZEGO RZĘDU - zwraca inną funkcję (check), która
#          sprawdza, czy wynik testu jest co najmniej równy limitowi. Program sprawdza
#          wyniki 52 i 39 przy progu 50, a potem przy progu 60.


def min_pts(limit):
    def check(pts):                          # funkcja zdefiniowana w środku innej funkcji
        if pts >= limit:                     # pamięta limit z funkcji zewnętrznej
            return True
        return False
    return check                             # zwracamy FUNKCJĘ (bez nawiasów - nie wywołujemy jej)


print("=== MIN 50 PTS TO PASS ===")
assess_test = min_pts(50)                    # assess_test to teraz funkcja check z limitem 50
print(f"52 pts -> {assess_test(52)}")
print(f"39 pts -> {assess_test(39)}")

print("=== MIN 60 PTS TO PASS ===")
assess_test = min_pts(60)                    # nowa funkcja check z limitem 60
print(f"52 pts -> {assess_test(52)}")
print(f"39 pts -> {assess_test(39)}")
