"""Модуль разбора параметров командной строки."""

import argparse
from calc import series, integration


def build_parser():
    """Создаёт и настраивает парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command", help="Доступные команды")

    # Команда solve
    solve_parser = subparsers.add_parser(
        "solve",
        help="Решение линейного или квадратного уравнения",
        allow_abbrev=False,
    )
    solve_parser.add_argument("-a", type=int, help="Коэффициент A")
    solve_parser.add_argument("-b", type=int, help="Коэффициент B")
    solve_parser.add_argument("-c", type=int, help="Коэффициент C")

    # Команда stats
    stats_parser = subparsers.add_parser(
        "stats",
        help="Вычисление показателей числовой последовательности",
        allow_abbrev=False,
    )
    stats_parser.add_argument("--input", help="Путь к файлу с числами")

    # Команда series
    series_parser = subparsers.add_parser(
        "series",
        help="Вычисление суммы знакочередующегося ряда",
        allow_abbrev=False,
    )
    series_parser.add_argument(
        "--func",
        choices=sorted(series.FORMULAS),
        required=True,
        help="Имя ряда",
    )
    group = series_parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int, help="Количество слагаемых")
    group.add_argument("--eps", type=float, help="Точность вычисления")

    # Команда integrate
    integrate_parser = subparsers.add_parser(
        "integrate",
        help="Численное интегрирование методом левых прямоугольников",
        allow_abbrev=False,
    )
    integrate_parser.add_argument(
        "--func",
        choices=sorted(integration.FUNCTIONS),
        required=True,
        help="Имя подынтегральной функции",
    )
    integrate_parser.add_argument("--from", dest="start", type=float, required=True, help="Нижний предел")
    integrate_parser.add_argument("--to", type=float, required=True, help="Верхний предел")
    integrate_parser.add_argument("--steps", type=int, required=True, help="Количество шагов")

    return parser
