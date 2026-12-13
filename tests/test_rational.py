from fractions import Fraction
from itertools import islice
from math import gcd

import pytest

from rationals_iterator import RationalsIterator

N = 100_000

def take(n):
    return list(islice(RationalsIterator(), n))


def test_first_elements():
    expected = [Fraction(0), Fraction(1), Fraction(-1), Fraction(1, 2),
                Fraction(-1, 2), Fraction(2), Fraction(-2), Fraction(1, 3),
                Fraction(-1, 3), Fraction(3), Fraction(-3), Fraction(1, 4),
                Fraction(-1, 4), Fraction(2, 3), Fraction(-2, 3),
                Fraction(3, 2), Fraction(-3, 2), Fraction(4), Fraction(-4)]
    assert take(len(expected)) == expected

def test_iterator_protocol():
    it = RationalsIterator()
    assert iter(it) is it
    assert next(it) == 0


def test_one_appears_exactly_once():
    # дошли до 1 -- и за 1000000 шагов больше её не встретим
    values = take(N)
    assert values.count(Fraction(1)) == 1
    assert values.count(Fraction(-1)) == 1
    assert values.count(Fraction(0)) == 1


def test_no_duplicates():
    values = take(N)
    assert len(set(values)) == len(values)


def test_all_in_lowest_terms():
    for q in take(N):
        assert gcd(q.numerator, q.denominator) == 1
        assert q.denominator > 0



def test_iterators_are_independent():
    a, b = RationalsIterator(), RationalsIterator()
    for _ in range(5):
        next(a)
    assert next(b) == 0


def test_does_not_stop():
    it = RationalsIterator()
    for _ in range(N):
        next(it)  # StopIteration не должен вылетать
