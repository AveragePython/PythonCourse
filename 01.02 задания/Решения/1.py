# Ввести число секунд. Вывести часы, минуты и секунды.

time = int(input("Введите количество секунд: "))

hours = time // 3600
minutes = (time - hours * 3600) // 60
seconds = time - hours * 3600 - minutes * 60

print(f'Часы: {hours}, минуты: {minutes}, секунды: {seconds}')