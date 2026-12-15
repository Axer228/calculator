# test_calculator.py
passed = 0
failed = 0


def run(answers):
    """Подменяет input и print, выполняет calculator.py, возвращает его вывод."""
    global input, print
    inputs = iter(answers)
    printed = []

    input = lambda *a: next(inputs)
    print = lambda *a, **k: printed.append(" ".join(map(str, a)))

    exec(open("calculator.py", encoding="utf-8").read())

    output = "\n".join(printed)
    del input, print  # возвращаем оригинальные input и print
    return output


def check(name, answers, expected):
    global passed, failed
    output = run(answers)
    if expected in output:
        passed += 1
        print("OK  ", name)
    else:
        failed += 1
        print("FAIL", name, "| ожидали:", expected, "| получили:", output)


check("сложение",        ["2", "+", "3", "нет"],        "Результат: 5.0")
check("вычитание",       ["10", "-", "4", "нет"],       "Результат: 6.0")
check("умножение",       ["2.5", "*", "4", "нет"],      "Результат: 10.0")
check("деление",         ["7", "/", "2", "нет"],        "Результат: 3.5")
check("степень",         ["2", "**", "10", "нет"],      "Результат: 1024.0")
check("остаток",         ["7", "%", "3", "нет"],        "Результат: 1.0")
check("деление на ноль", ["5", "/", "0", "нет"],        "Делить на ноль нельзя!")
check("не число",        ["abc", "нет"],                "Это не число, попробуйте ещё раз.")
check("неизвестная операция", ["1", "^", "2", "нет"],   "Неизвестная операция, попробуйте ещё раз.")
check("два расчёта подряд", ["2", "*", "3", "да", "10", "-", "4", "нет"], "Пока!")

print()
print(f"Пройдено: {passed}, упало: {failed}")
if failed:
    raise SystemExit(1)
