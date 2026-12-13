from fractions import Fraction
from math import gcd


class RationalsIterator:
    """Бесконечный итератор по Q: обход таблицы p/q по диагоналям p + q = s."""

    def __init__(self) -> None:
        self._zero_done = False
        self._s = 2        # номер диагонали: p + q = s
        self._p = 1        # позиция на диагонали, q = s - p
        self._pending = None  # со знаком минус

    def __iter__(self):
        return self

    def __next__(self):
        if not self._zero_done:
            self._zero_done = True
            return Fraction(0)

        if self._pending is not None:
            result, self._pending = self._pending, None
            return result

        while True:
            p, q = self._p, self._s - self._p
            # сдвигаемся к следующей клетке таблицы
            if p < self._s - 1:
                self._p += 1
            else:
                self._s += 1
                self._p = 1
            # пропускаем сократимые дроби, они уже встречались
            if gcd(p, q) == 1:
                self._pending = Fraction(-p, q)
                return Fraction(p, q)



