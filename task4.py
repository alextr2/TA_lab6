def squares(n: int):
    """Генератор квадратів чисел від 0 до n-1."""
    for i in range(n):
        yield i * i


n = int(input("Введіть n: "))
for value in squares(n):
    print(value)