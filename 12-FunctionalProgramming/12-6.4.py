# Zadanie 12-6.4 - Sześciany liczb 1-20 (map)
# Co robi: dla liczb od 1 do 20 liczy trzecią potęgę każdej z nich (map + lambda) i je wypisuje.

numbers = list(range(1, 21))                 # 1..20 (21 nie wchodzi)

cubes = list(map(lambda n: n ** 3, numbers)) # ** 3 - trzecia potęga

print('Numbers:', numbers)
print('Third powers:', cubes)
