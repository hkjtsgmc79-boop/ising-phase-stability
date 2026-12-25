"""Rational checks of the cut, Gaussian and doubling estimates. No enumeration."""
from fractions import Fraction as F


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    # Coefficients for the signed difference and the separator interpolation.
    assert (0 - 1 - 2 - 2, 1 + 2 + 4 + 1) == (-5, 8)
    assert F(1, 2) / (1 - F(1, 4)) * 6 == 4
    assert F(1, 8)*96/2 == 6
    assert 1 + F(1, 8) == F(9, 8)
    # Crude doubling, both block comparison penalties, and sign propagation.
    assert 4 + 2*3 + 9 == 19 and 19*6 == 114
    assert F(6, 8)+F(6, 64)+F(114, 512) < 2
    assert F(6, 8)+F(114, 64) < 3
    assert F(1189, 1000)**4 < 2 and F(708, 1000)**2 > F(1, 2)
    assert F(1000, 189)+F(1000, 292) < 10
    assert F(409600, 128*100) == F(8, 5)*20
    assert 409600//(4*128) == 800
    # e > 27/10 from the first five Taylor coefficients.
    e = F(27, 10)
    assert sum(map(F, [1, 1]))+F(1, 2)+F(1, 6)+F(1, 24) > e
    assert 8192*e**(-12)+e**(-64) < 1
    assert 1024*e**(-3180)+e**(-17) < 1
    # Sign-restricted spectral costs and the final induction.
    xi = 17*e**(-20)
    assert F(1, 1000)/e+100*xi < F(1, 1000)
    assert 4+2*3**2+6**2 == 58
    assert 116*10000*xi < 1
    assert F(116, 1000)+731000*e**(-18) < 1
    assert F(1, 8)/(1-F(1, 8)) == F(1, 7)
    # Nonvacuous example. log(2)<0.7 since exp(0.7)>2.
    h = F(7, 10)
    assert 1+h+h*h/2+h**3/6 > 2
    assert 511*h < 360 and 2000000*4*F(1, 4)**2 >= 409600
    print("Selected scalar inequalities verified exactly.")


if __name__ == "__main__":
    main()
