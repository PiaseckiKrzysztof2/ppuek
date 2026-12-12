# Zadanie 12-1.8 - Inicjały (lambda)
# Co robi: funkcja anonimowa initials zwraca pierwsze litery imienia i nazwiska,
#          np. initials('Jan', 'Kowalski') -> 'JK'.

initials = lambda name, surname: name[0] + surname[0]    # [0] - pierwsza litera napisu

print(initials('Jan', 'Kowalski'))
print(initials('Anna', 'Nowak'))
