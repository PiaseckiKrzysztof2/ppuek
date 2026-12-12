# Zadanie 12-6.7 - Skoki narciarskie
# Co robi: każdy skoczek ma 5 ocen od sędziów. Odrzucamy najwyższą i najniższą, a pozostałe
#          3 sumujemy. map z lambdą robi to dla każdego skoczka: [48, 54, 52, 51].

ratings = [(17, 15, 16, 17, 15),
           (16, 18, 19, 17, 19),
           (19, 15, 15, 19, 18),
           (18, 17, 19, 15, 16)]

scores = list(map(lambda r: sum(r) - max(r) - min(r), ratings))   # suma wszystkich minus najwyższa minus najniższa

print(scores)
