import random
from fractions import Fraction

def overall_survival(a, sE, sL):
    return a * sE + (1 - a) * sL

def mortality_rate(I, a, sE, sL):
    return I * (1 - overall_survival(a, sE, sL))

def main():
    rng = random.Random(20032)
    for _ in range(5000):
        I = Fraction(rng.randint(10, 500), rng.randint(1, 20))
        a1 = Fraction(rng.randint(1, 45), 100)
        a2 = a1 + Fraction(rng.randint(1, 45), 100)
        sL = Fraction(rng.randint(5, 40), 100)
        sE = sL + Fraction(rng.randint(5, 50), 100)
        assert mortality_rate(I, a1, sE, sL) / I == 1 - sL - a1 * (sE - sL)
        assert (mortality_rate(I, a1, sE, sL) / I) - (mortality_rate(I, a2, sE, sL) / I) == (a2 - a1) * (sE - sL)
        assert mortality_rate(I, a1, sE, sL) - mortality_rate(I, a2, sE, sL) == I * (a2 - a1) * (sE - sL)
        assert mortality_rate(I, a2, sE, sL) < mortality_rate(I, a1, sE, sL)

        # Kitagawa + supermodularity
        sLL = Fraction(rng.randint(5, 30), 100)
        sLH = sLL + Fraction(rng.randint(1, 15), 100)
        sEL = Fraction(rng.randint(45, 70), 100)
        sEH = sEL + (sLH - sLL) + Fraction(rng.randint(1, 20), 100)
        d_joint = overall_survival(a2, sEH, sLH) - overall_survival(a1, sEL, sLL)
        d_stage = overall_survival(a2, sEL, sLL) - overall_survival(a1, sEL, sLL)
        d_treat = overall_survival(a1, sEH, sLH) - overall_survival(a1, sEL, sLL)
        inter = (a2 - a1) * ((sEH - sEL) - (sLH - sLL))
        assert d_joint == d_stage + d_treat + inter
        assert d_joint > d_stage + d_treat

        # Prevention + screening cascade
        v = Fraction(rng.randint(5, 90), 100)
        S0 = Fraction(rng.randint(10, 50), 100)
        S1 = S0 + Fraction(rng.randint(5, 40), 100)
        M0 = I * (1 - S0)
        Mcomb = (1 - v) * I * (1 - S1)
        assert M0 - Mcomb == v * I * (1 - S0) + (1 - v) * I * (S1 - S0)
        assert Mcomb < (1 - v) * I * (1 - S0)
        assert Mcomb < I * (1 - S1)

        # Global MIR convex hull
        Is = [Fraction(rng.randint(1, 100), 1) for _ in range(4)]
        mirs = [Fraction(rng.randint(10, 80), 100) for _ in range(4)]
        gmir = sum(x * y for x, y in zip(Is, mirs)) / sum(Is)
        assert min(mirs) <= gmir <= max(mirs)

    # Exact Lean RatQ witness check
    aL, aH = Fraction(3, 10), Fraction(7, 10)
    sEL, sLL = Fraction(7, 10), Fraction(1, 5)
    sEH, sLH = Fraction(9, 10), Fraction(3, 10)
    assert overall_survival(aL, sEL, sLL) == Fraction(7, 20)
    assert overall_survival(aH, sEH, sLH) == Fraction(18, 25)
    assert (aH - aL) * ((sEH - sEL) - (sLH - sLL)) == Fraction(1, 25)
    print("HLTH-20032 VERIFY_ALL_PASS (5000 randomized Fraction trials + exact witness)")

if __name__ == "__main__":
    main()
