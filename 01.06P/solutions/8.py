# Ввести N. Вывести `N!` = 1 × 2 × ... × N.

n = int(input())
s = 1
for i in range(2, n+1):
    s *= i
print(s)