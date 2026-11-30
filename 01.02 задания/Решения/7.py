# Ввести сумму покупки и сколько денег дал покупатель. Вывести сдачу.

amount = float(input("Сумма: "))
money = float(input("Сколько дали: "))
print(f'Сдача: {money - amount}')