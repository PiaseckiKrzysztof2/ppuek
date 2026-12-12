# Zadanie 12-3.2 - Liczba liter w każdym słowie (map)
# Co robi: dzieli zdanie na słowa i za pomocą map + lambdy zamienia każde słowo
#          na liczbę jego liter: [1, 10, 5, 4, 3].

sentence = 'I completely agree with you'

result = list(map(lambda word: len(word), sentence.split()))   # split - lista słów, map - len dla każdego

print('Text:', sentence)
print('No. of letters in words:', result)
