def fibonacci_numbers(n):
    """
    Возвращает список первых n чисел Фибоначчи.

    Args:
        n (int): Количество чисел Фибоначчи для генерации

    Returns: 
        list: Список из n чисел Фибоначчи
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    fib_list = [0, 1]
    for i in range(2, n):
        fib_list.append(fib_list[i - 1] + fib_list[i - 2])

    return fib_list


def bubble_sort(numbers):
    """
    Сортирует список чисел методом пузырька.

    Args:
        numbers (list): Список чисел для сортировки

    Returns:
        list: Отсортированная копия списка
    """
    # Создаем копию списка, чтобы не изменять оригинал
    sorted_list = numbers.copy()
    n = len(sorted_list)

    for i in range(n):
        # Флаг для оптимизации - если не было обменов, список уже отсортирован
        swapped = False

        for j in range(0, n - i - 1):
            if sorted_list[j] > sorted_list[j + 1]:
                # Меняем элементы местами
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
                swapped = True

        # Если не было обменов, выходим досрочно
        if not swapped:
            break

    return sorted_list


def sieve_of_eratosthenes(n):
    """
    Находит все простые числа до n с помощью решета Эратосфена.

    Args:
        n (int): Верхняя граница для поиска простых чисел

    Returns:
        list: Список простых чисел до n
    """
    if n < 2:
        return []

    # Создаем список от 0 до n, изначально все True
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False  # 0 и 1 не являются простыми

    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            # Помечаем все кратные i как составные
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    # Собираем простые числа
    primes = [i for i in range(2, n + 1) if is_prime[i]]

    return primes


# Примеры использования функций
if __name__ == "__main__":
    print("Библиотека функций")
    print("=" * 50)

    # Тестирование чисел Фибоначчи
    print("1. Числа Фибоначчи:")
    print(f"fibonacci_numbers(10) = {fibonacci_numbers(10)}")
    print(f"fibonacci_numbers(5) = {fibonacci_numbers(5)}")
    print(f"fibonacci_numbers(1) = {fibonacci_numbers(1)}")
    print()

    # Тестирование сортировки пузырьком
    print("2. Сортировка пузырьком:")
    test_list1 = [64, 34, 25, 12, 22, 11, 90]
    print(f"Исходный список: {test_list1}")
    print(f"Отсортированный: {bubble_sort(test_list1)}")

    test_list2 = [5, 2, 8, 1, 9]
    print(f"Исходный список: {test_list2}")
    print(f"Отсортированный: {bubble_sort(test_list2)}")
    print()

    # Тестирование решета Эратосфена
    print("3. Решето Эратосфена:")
    print(f"Простые числа до 30: {sieve_of_eratosthenes(30)}")
    print(f"Простые числа до 50: {sieve_of_eratosthenes(50)}")
    print(f"Простые числа до 10: {sieve_of_eratosthenes(10)}")