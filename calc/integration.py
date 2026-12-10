"""Модуль для численного интегрирования методом левых прямоугольников."""

import math

MAX_STEPS = 100000
DIGITS = 4


def func_ratio(x):
    """Подынтегральная функция F(x) = x / (x + 1)."""
    return x / (x + 1)


def func_root(x):
    """Подынтегральная функция F(x) = sqrt(x^2 + 1)."""
    return math.sqrt(x * x + 1)


# Формат записи: (функция, текстовая формула, нижняя граница, верхняя граница, включены ли границы)
FUNCTIONS = {
    "ratio": (func_ratio, "F(x) = x / (x + 1)", 0.0, 20.0, True),
    "root": (func_root, "F(x) = sqrt(x^2 + 1)", -5.0, 5.0, False),
}


def validate_params(func_name, a, b, steps):
    """Проверяет пределы интегрирования и количество шагов."""
    if not (math.isfinite(a) and math.isfinite(b)):
        raise ValueError("пределы интегрирования должны быть конечными числами")

    if a >= b:
        raise ValueError("начальный предел должен быть строго меньше конечного")

    _, _, low, high, inclusive = FUNCTIONS[func_name]
    if inclusive:
        if a < low or b > high:
            raise ValueError("предел вне допустимого промежутка")
    else:
        if a <= low or b >= high:
            raise ValueError("предел вне допустимого промежутка")

    if not (1 <= steps <= MAX_STEPS):
        raise ValueError("количество шагов вне диапазона")


def integrate(func, a, b, steps):
    """Вычисляет определённый интеграл методом левых прямоугольников."""
    dx = (b - a) / steps
    result = 0.0
    for i in range(steps):
        x = a + i * dx
        result += func(x) * dx
    return result
