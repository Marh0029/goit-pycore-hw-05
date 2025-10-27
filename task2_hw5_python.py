import re
from typing import Callable, Generator


def generator_numbers(text: str) -> Generator[float, None, None]:
    """
    Генератор, який знаходить усі дійсні числа у тексті
    та повертає їх одне за одним.

    :param text: Вхідний текст із числами.
    :yield: Числа типу float.
    """
    # Шукаємо усі дійсні числа (наприклад: 1000.01, 27.45, 324.00)
    pattern = r"\b\d+\.\d+\b"
    for match in re.findall(pattern, text):
        yield float(match)


def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """
    Обчислює загальний прибуток на основі чисел,
    які повертає функція-генератор.

    :param text: Вхідний текст із числами.
    :param func: Функція-генератор (наприклад, generator_numbers).
    :return: Сума усіх чисел (float).
    """
    return sum(func(text))


if __name__ == "__main__":
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими надходженнями "
        "27.45 і 324.00 доларів."
    )

    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")  # Очікувано: 1351.46