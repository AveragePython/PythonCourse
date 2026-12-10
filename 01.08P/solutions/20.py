# Ввести строку. Посчитать количество гласных букв
# (а, е, ё, и, о, у, ы, э, ю, я — без учёта регистра).

s = input()
counter = 0
for letter in s:
    if letter in 'аеёиоуыэюя' or letter in 'АЕЁИОУЫЭЮЯ':
        counter += 1
print(counter)