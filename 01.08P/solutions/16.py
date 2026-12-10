# Ввести N. Вывести сумму 1 + 2 + ... + N.

s = 0
n = int(input())
for i in range(1, n + 1):
    s += i
print(s)