"""Exact rational checks for selected scalar bounds. No lattice enumeration."""
from fractions import Fraction as F


def exp_upper(x, order=16):
    """Taylor polynomial with a geometric bound on the positive tail."""
    term = total = F(1)
    for k in range(1, order + 1):
        term *= x / k
        total += term
    return total + term * x / (order + 1) / (1 - x / (order + 2))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    # Lemma 4. With U <= 1/8, y = (exp(U)-1)^2/2 <= c U^2.
    c = F(16, 15)**2 / 2
    assert c / (1 - c / 64) < F(3, 5)
    a, b = F(201, 100), F(406, 100)
    assert 2 + F(3, 5*64) <= a
    assert 4 + F(3, 5*64)*(2 + a*a) <= b and b/64 < F(1, 8)
    assert F(3, 5)*(4 + 2*a*a + b*b) < 18
    assert 18 < 64
    # End sums and weights for the three successive doublings.
    areas, weights = [1, 2, 4], [4, 2, 1]
    linear, square = [sum(w*a**k for a, w in zip(areas, weights)) for k in (1, 2)]
    t = F(5, 3)
    assert 4*square*exp_upper(t) < 600
    assert 4*linear*(4 + 8/t + 8/t**2) < 600
    # Relative bound. The dyadic comparison starts at q=8.
    assert F(32, 9)**4 >= 8**2
    assert 14*(exp_upper(F(4, 63))-1) < 1
    # Path estimate and finite pole count.
    assert F(8**2*257, 100) < 13**2
    assert F(3, 2) + (16 + F(1, 16))/8 < 4
    assert 480*exp_upper(F(1)) < 1500
    assert 16*(8*(9+3)+576+24) < 100000
    assert 200000/(F(1, 129)-F(1, 512)) < 40000000
    print("Selected scalar inequalities verified exactly.")


if __name__ == "__main__":
    main()
