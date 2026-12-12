# Zadanie 12-4.3 - Średnia ocen bez dwój (filter)
# Co robi: odrzuca oceny 2.0 (filter + lambda) i liczy średnią z pozostałych ocen.
#          (W treści zadania ostatnia ocena jest zapisana z literówką "2,0" - tu jest 2.0.
#          Średnia wychodzi 3.857..., czyli po zaokrągleniu 3.86; w przykładzie z treści jest 3.85.)

grades = [3.0, 5.0, 2.0, 3.5, 4.0, 4.0, 3.5, 2.0, 4.0, 2.0]

positive = list(filter(lambda g: g != 2.0, grades))   # != - różne od
mean = sum(positive) / len(positive)

print(f'Arithmetic mean for grades <> 2.0 is {mean:.2f}')
