"""Exact rational discrete version of the two-error criterion."""

from fractions import Fraction
from itertools import product


for masses in product(range(1, 5), repeat=4):
    errors = []
    # The two exponent masses use F and F² on a four-point period.
    for shift in range(4):
        shifted = masses[shift:] + masses[:shift]
        p_error = Fraction(sum(a * b for a, b in zip(shifted, (1, 1, 0, 0))), sum(masses))
        q_error = Fraction(sum(a * a * b for a, b in zip(shifted, (0, 0, 1, 1))),
                           sum(a * a for a in masses))
        errors.append((p_error, q_error))
    assert sum(p for p, _ in errors) / 4 == Fraction(1, 2)
    assert sum(q for _, q in errors) / 4 == Fraction(1, 2)
    assert any(p + q <= 1 for p, q in errors)

print("256 four-point inputs: both translation averages and common-shift bound passed exactly.")
