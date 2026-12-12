# Zadanie 12-4.2 - Fotoradar (filter)
# Co robi: z prędkości zmierzonych przez fotoradar wybiera (filter + lambda) te,
#          które są większe niż dozwolone 50 km/h: 54 i 68.

speeds = [48, 47, 54, 50, 42, 68, 39, 46]
speed_limit = 50

too_fast = list(filter(lambda s: s > speed_limit, speeds))   # 50 nie jest za szybko (> a nie >=)

print('Recorded values:', ','.join(map(str, speeds)))       # map(str, ...) - każdą liczbę zamienia na napis
print('Speed too high:', ','.join(map(str, too_fast)))
