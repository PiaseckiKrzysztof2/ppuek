# Zadanie 12-1.5 - Średnia prędkość (zwykła funkcja)
# Co robi: wczytuje odległość w km oraz czas jazdy (godziny i minuty) i liczy średnią
#          prędkość: odległość / czas w godzinach. Np. 70 km w 1 h 23 min -> 50.6 km/h.


def avg_speed(distance, hours, minutes):
    time_in_hours = hours + minutes / 60     # minuty zamieniamy na część godziny
    return distance / time_in_hours


distance = float(input('Enter distance in km: '))
hours = int(input('Enter number of travel hours: '))
minutes = int(input('Enter number of travel minutes: '))

print(f'Average speed: {avg_speed(distance, hours, minutes):.1f} km/h')   # :.1f - 1 miejsce po przecinku
