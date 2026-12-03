# Ввести два числа и знак операции (`+`, `-`, `*`, `/`).
# Вывести результат.

number1 = float(input())
number2 = float(input())
sign = input()

match sign:
    case "+":
        print(number1 + number2)
    case "*":
        print(number1 * number2)
    case '-':
        print(number1 - number2)
    case '/':
        if number2 != 0:
            print(number1 / number2)
        else:
            print("На ноль делить нельзя!")