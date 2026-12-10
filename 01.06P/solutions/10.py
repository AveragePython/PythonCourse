# Вывести числа от 1 до 100. Но:
# - если число делится на 3 — вместо числа «Fizz»;
# - если на 5 — «Buzz»;
# - если на 15 — «FizzBuzz»;
# - иначе — само число.

for number in range(1, 101):
    if number % 15 == 0:
        print('FizzBuzz')
    if number % 3 == 0:
        print('Fizz')
    if number % 5 == 0:
        print('Buzz')
    else:
        print(number)