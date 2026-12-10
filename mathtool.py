"""Точка входа консольного приложения mathtool."""

import sys
import cli
from calc import equation, stats, series, integration


def get_int_input(prompt):
    """Запрашивает целое число с клавиатуры."""
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("коэффициент не является целым числом")


def handle_solve(args):
    """Обрабатывает команду solve."""
    coeffs = [args.a, args.b, args.c]
    if all(x is None for x in coeffs):
        a = get_int_input("Введите A: ")
        b = get_int_input("Введите B: ")
        c = get_int_input("Введите C: ")
    elif any(x is None for x in coeffs):
        raise ValueError("укажите все три коэффициента либо ни одного")
    else:
        a, b, c = args.a, args.b, args.c

    kind, d, roots = equation.solve(a, b, c)

    print(f"Уравнение {kind}")
    if d is not None:
        print(f"Дискриминант: {d}")

    if kind == "квадратное" and len(roots) == 0:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    elif len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")

    return 0


def handle_stats(args):
    """Обрабатывает команду stats."""
    if args.input is not None:
        with open(args.input, encoding="utf-8-sig") as handle:
            text = handle.read()
    else:
        text = sys.stdin.read()

    values = stats.parse_numbers(text)

    for label, func, form in stats.REPORT:
        val = func(values)
        if val is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {val:{form}}")

    return 0


def handle_series(args):
    """Обрабатывает команду series."""
    term_func, formula = series.FORMULAS[args.func]

    if args.terms is not None:
        result, count = series.sum_by_terms(term_func, args.terms)
    else:
        result, count = series.sum_by_eps(term_func, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")

    return 0


def handle_integrate(args):
    """Обрабатывает команду integrate."""
    integration.validate_params(args.func, args.start, args.to, args.steps)
    func, formula, _, _, _ = integration.FUNCTIONS[args.func]

    result = integration.integrate(func, args.start, args.to, args.steps)

    print(formula)
    print(f"Значение интеграла: {result:.{integration.DIGITS}f}")

    return 0


def main(argv):
    """Главная функция приложения."""
    parser = cli.build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return 0

    handlers = {
        "solve": handle_solve,
        "stats": handle_stats,
        "series": handle_series,
        "integrate": handle_integrate,
    }

    try:
        handler = handlers.get(args.command)
        if handler:
            return handler(args)
        return 0
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
