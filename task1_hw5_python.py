def caching_fibonacci():
    # Створюємо порожній словник для кешування обчислень
    cache = {}

    def fibonacci(n):
        """
        Рекурсивна функція для обчислення n-го числа Фібоначчі
        з використанням кешу.
        """
        # Базові випадки
        if n <= 0:
            return 0
        elif n == 1:
            return 1

        # Якщо значення вже є у кеші — повертаємо його
        if n in cache:
            return cache[n]

        # Інакше обчислюємо рекурсивно та додаємо в кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # Повертаємо функцію fibonacci (замикання)
    return fibonacci
if __name__ == "__main__":
    fib = caching_fibonacci()
    print(fib(10))  # Виведе 55
    print(fib(15))  # Виведе 610
    print(fib(20))  # Виведе 6765