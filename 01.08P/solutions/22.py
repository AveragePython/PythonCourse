# Ввести N. Вывести сумму всех чётных чисел от 1 до N.

n = int(input())
s = 0
for i in range(2, n + 1, 2):
    s += i
print(s)