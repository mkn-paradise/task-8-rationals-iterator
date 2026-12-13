from fractions import Fraction
from itertools import islice

from rationals_iterator import RationalsIterator


def main() -> None:
    it = RationalsIterator()
    print("\niter(it) is it:", iter(it) is it)
    print("next(it):", next(it), next(it), next(it))

    print("\nFraction(6, 4) == Fraction(3, 2):", Fraction(6, 4) == Fraction(3, 2))
    seen = list(islice(RationalsIterator(), 1000))
    print("6/4 встречается раз:", seen.count(Fraction(6, 4)))

    n = 100_000
    values = list(islice(RationalsIterator(), n))
    print(f"\nЗа {n} шагов:")
    print("  элементов:", len(values))
    print("  уникальных:", len(set(values)))
    print("  единица встретилась раз:", values.count(Fraction(1)))
    print("  последний элемент:", values[-1])


if __name__ == "__main__":
    main()
