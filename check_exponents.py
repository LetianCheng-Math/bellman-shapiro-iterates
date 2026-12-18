"""Exact verification of the exponent in exceptional-intervals.tex.

B(s) denotes the exponent for the additive energy of zeta zeros.
The rows are taken from Gafni and Tao, Table 2. Some ranges have
been enlarged to rational endpoints or combined by taking a maximum.
The last function also checks the limiting exponents of the three
Dirichlet polynomials in the proof of the local mean-square estimate.
"""
from fractions import Fraction as F

beta = F(183, 260)
cut = F(79, 100)
half, two_thirds, seven_tenths = F(1, 2), F(2, 3), F(7, 10)
a, b, c, d, e = F(165, 226), F(42, 55), F(79, 103), F(84, 109), F(74, 100)
# Each row is (left, right, p, q, r, s), giving (p+q*x)/(r+s*x).
rows = [
    (half, two_thirds, 10, -11, 2, -1),
    (two_thirds, seven_tenths, 18, -19, 4, -2),
    (seven_tenths, b, 90, -95, 6, 10),
    (seven_tenths, a, 90, -88, 15, 2),
    (a, e, 457, -546, 122, -116),
    (b, c, 18, -19, -66, 90),
    (b, c, 54, -57, -4, 16),
    (c, d, 18, -19, -54, 74),
    (c, d, 90, -95, -6, 26),
    (d, cut, 18, -19, -18, 27),
    (d, cut, 40, -36, -5, 20),
]


def check_frequency_bounds():
    # At sigma0 = 5/12 - eps/2 the two branches for E_i are
    # strictly increasing in sigma0 and agree at the endpoint.
    critical = F(5, 12)
    assert half + F(12, 5)*critical == F(3, 2)
    assert F(1, 4) + 3*critical == F(3, 2)
    assert half + 6*critical == 3
    assert 1 - 2*critical == F(1, 6)
    assert 2*critical - F(39, 100) < half
    assert 2*F(13, 100) < F(7, 25)
    assert 1-F(7, 25) > beta
    assert 1-critical == F(7, 12)
    assert F(19, 35) - half == F(3, 70)
    assert half < F(19, 35) < 1-critical < beta
    # Combining the E_i bounds with 4*w_1 >= r - 1/2 + 2*b_1.
    # Vector order: constant, b_1, w_1, w_2, w_3, r, u.
    # 3 - E_2 - E_3, after substituting b_2 + b_3 = 1 - b_1.
    e_slack = [-1, 4, 0, 8, 8, -2, -4]
    fourth_slack = [half, -2, 4, 0, 0, -1, 0]
    assert [a + 2*b for a, b in zip(e_slack, fourth_slack)] == [
        0, 0, 8, 8, 8, -4, -4]
    print("absolute window exponent", 1-critical)
    print("signed window exponent", F(19, 35))


def main():
    # The irrational switch points in the table lie in the padded intervals.
    assert (539-460*seven_tenths)**2 >= 42121 >= (539-460*a)**2
    assert (8240*a-5831)**2 <= 60001 <= (8240*e-5831)**2
    assert (1273-1184*d)**2 >= 128689 >= (1273-1184*cut)**2
    assert b <= F(97, 127) <= c and c <= F(33, 43) <= d
    maximum = -1
    for i, (lo, hi, p, q, r, s) in enumerate(rows, 1):
        # After clearing 2*(r+s*x), the inequality
        # 4*x - 3 + B(x)/2 <= beta is a quadratic >= 0.
        # The minimum on the interval is attained at an endpoint or vertex.
        assert lo <= hi and min(r+s*lo, r+s*hi) > 0
        A = -8*s
        B = 2*(beta+3)*s - 8*r - q
        C = 2*(beta+3)*r - p
        test = [lo, hi]
        if A > 0 and lo < -B/(2*A) < hi:
            test.append(-B/(2*A))
        def margin(x):
            return A*x*x + B*x + C
        slack = min(map(margin, test))
        assert slack >= 0, (i, test, slack)
        maximum = max(maximum, *(4*x-3+(p+q*x)/(2*(r+s*x)) for x in test))
        print(f"row {i:2d}   [{lo}, {hi}]   minimum cleared margin = {slack}")
    assert maximum == beta
    assert 4*seven_tenths-3+F(47,52) == beta
    assert beta-half == F(53,260)
    print("measure exponent", beta)
    print("covering exponent", beta-half)
    check_frequency_bounds()


if __name__ == "__main__":
    main()
