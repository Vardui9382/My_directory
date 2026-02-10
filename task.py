def cube_number(x):
    return x ** 3

num = float(input("Введите число: "))
result = cube_number(num)

with open("result.txt", "w", encoding="utf-8") as f:
    f.write(str(round(result,2)))

print(f"Результат {result:.2f} сохранён в файле result.txt")