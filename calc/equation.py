"""Модуль для решения линейных и квадратных уравнений."""

import math

MAX_VALUE = 10000


def validate_coefficients(a, b, c):
    """Проверяет коэффициенты на соответствие ограничениям."""
    coefficients = {"A": a, "B": b, "C": c}
    for name, value in coefficients.items():
        if abs(value) > MAX_VALUE:
            raise ValueError(f"коэффициент {name} вне допустимого диапазона")


def solve(a, b, c):
    """Решает уравнение A*x^2 + B*x + C = 0.
    Возвращает кортеж: (вид_уравнения, дискриминант, список_корней).
    """
    validate_coefficients(a, b, c)

    if a == 0:
        if b == 0:
            raise ValueError("это не уравнение, неизвестное отсутствует")
        x = -c / b
        return "линейное", None, [x]

    d = b * b - 4 * a * c
    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        return "квадратное", d, [x1, x2]
    elif d == 0:
        x = -b / (2 * a)
        return "квадратное", d, [x]
    else:
        return "квадратное", d, []
