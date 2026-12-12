# Zadanie 12-1.6 - Średnia prędkość (lambda)
# Co robi: to samo co 12-1.5, ale avg_speed jest funkcją anonimową (lambda).

avg_speed = lambda distance, hours, minutes: distance / (hours + minutes / 60)   # lambda może mieć kilka parametrów

distance = float(input('Enter distance in km: '))
hours = int(input('Enter number of travel hours: '))
minutes = int(input('Enter number of travel minutes: '))

print(f'Average speed: {avg_speed(distance, hours, minutes):.1f} km/h')
