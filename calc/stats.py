"""Модуль для расчёта статистических показателей числовой последовательности."""

import math

MAX_COUNT = 20
MAX_ABS_VALUE = 10000


def parse_numbers(text):
    """Извлекает числа из строки и проверяет их на соответствие ограничениям."""
    tokens = text.split()
    values = []

    for token in tokens:
        try:
            val = float(token)
        except ValueError:
            raise ValueError(f"{token} не является числом")

        if not math.isfinite(val):
            raise ValueError(f"{token} не является конечным числом")

        if abs(val) > MAX_ABS_VALUE:
            raise ValueError(f"число {val} вне допустимого диапазона")

        values.append(val)

    if len(values) == 0:
        raise ValueError("последовательность пуста")

    if len(values) > MAX_COUNT:
        raise ValueError(f"количество чисел превышает {MAX_COUNT}")

    return values


def count(values):
    """Возвращает количество чисел."""
    return len(values)


def total_sum(values):
    """Возвращает сумму чисел."""
    res = 0.0
    for val in values:
        res += val
    return res


def mean(values):
    """Возвращает среднее арифметическое."""
    return total_sum(values) / len(values)


def sum_squares(values):
    """Возвращает сумму квадратов чисел."""
    res = 0.0
    for val in values:
        res += val ** 2
    return res


def rms(values):
    """Возвращает среднее квадратическое."""
    return math.sqrt(sum_squares(values) / len(values))


def _sum_sq_deviations(values):
    """Вспомогательная функция: сумма квадратов отклонений от среднего."""
    avg = mean(values)
    res = 0.0
    for val in values:
        res += (val - avg) ** 2
    return res


def variance(values):
    """Возвращает дисперсию (смещённую, по N)."""
    return _sum_sq_deviations(values) / len(values)


def std_dev_pop(values):
    """Возвращает СКО (среднее квадратическое отклонение, по N)."""
    return math.sqrt(variance(values))


def std_dev_sample(values):
    """Возвращает стандартное отклонение (несмещённое, по N - 1)."""
    if len(values) < 2:
        return None
    return math.sqrt(_sum_sq_deviations(values) / (len(values) - 1))


def minimum(values):
    """Возвращает наименьшее значение."""
    res = values[0]
    for val in values:
        if val < res:
            res = val
    return res


def maximum(values):
    """Возвращает наибольшее значение."""
    res = values[0]
    for val in values:
        if val > res:
            res = val
    return res


def count_positive(values):
    """Возвращает количество положительных чисел."""
    res = 0
    for val in values:
        if val > 0:
            res += 1
    return res


def count_negative(values):
    """Возвращает количество отрицательных чисел."""
    res = 0
    for val in values:
        if val < 0:
            res += 1
    return res


REPORT = [
    ("Количество", count, "d"),
    ("Сумма", total_sum, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", sum_squares, ".3f"),
    ("Ср. кв.", rms, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", std_dev_pop, ".3f"),
    ("Станд. откл.", std_dev_sample, ".3f"),
    ("Наименьшее", minimum, ".3f"),
    ("Наибольшее", maximum, ".3f"),
    ("Положительных", count_positive, "d"),
    ("Отрицательных", count_negative, "d"),
]
