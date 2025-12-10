def recursive_sum(numbers: list[int]) -> int:
    """Повертає суму елементів списку рекурсивно."""
    if not numbers:              # базовий випадок: порожній список
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


raw = input("Введіть числа через пробіл: ")
nums = [int(x) for x in raw.split()]
result = recursive_sum(nums)
print("Сума елементів списку:", result)

