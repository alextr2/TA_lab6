try:
    n = int(input("Введіть n: "))

    if n < 1:
        raise ValueError("n має бути додатним цілим числом")

    squares = [i ** 2 for i in range(1, n + 1) if i ** 2 <= 100]
    print("Квадрати:", squares)

except ValueError as error:
    print("Помилка: n має бути додатним цілим числом")
