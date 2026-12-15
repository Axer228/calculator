while True:
    try:
        num1 = float(input("Введите первое число: "))
        op = input("Введите операцию (+, -, *, /, **, %): ")
        num2 = float(input("Введите второе число: "))

        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            result = num1 / num2
        elif op == "**":
            result = num1 ** num2
        elif op == "%":
            result = num1 % num2
        else:
            print("Неизвестная операция, попробуйте ещё раз.")
            continue

        print(f"Результат: {result}")
    except ZeroDivisionError:
        print("Делить на ноль нельзя!")
    except ValueError:
        print("Это не число, попробуйте ещё раз.")

    again = input("Посчитать ещё? (да/нет): ")
    if again.lower() != "да":
        print("Пока!")
        break


#created by axer