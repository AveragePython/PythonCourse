# Ввести два натуральных числа. Вывести их наибольший общий делитель.

a = int(input())
b = int(input())
divider = 1
for i in range(2, max(a, b)):
    if a % i == 0 and b % i == 0:
        divider = i
print(divider)