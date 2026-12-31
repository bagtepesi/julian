#!/usr/bin/env python3
"""Independent symbolic checks for the black-hole discussion handoff.

Run with Python 3 and SymPy:
    python3 black_holes_metric_checks.py

Geometrized units G = c = 1. m is mass in length units; r_s = 2m.
Checks use the Schwarzschild chart away from r_s, then examine the independently
regular EF and Lemaître metric expressions at r_s. The curvature scalar is
computed from the Levi-Civita connection and the Riemann tensor, not entered
as a predetermined output. No conclusions about general/quantum spacetimes
or observational data are implied by these checks.
"""

from itertools import product
import sympy as sp


def assert_equal(observed, expected, label):
    """Check symbolic rather than structural equality."""
    if isinstance(observed, sp.MatrixBase):
        error = (observed - expected).applyfunc(sp.simplify)
        assert error == sp.zeros(*observed.shape), (label, error)
    else:
        error = sp.trigsimp(sp.simplify(observed - expected))
        assert error == 0, (label, error)
    print(f"PASS {label}")


def verify_coordinates():
    r, rs = sp.symbols("r r_s", positive=True)
    f = 1 - rs / r
    old = sp.diag(-f, 1/f)

    # [dt,dr] expressed in terms of [dv,dr].
    ef_jac = sp.Matrix([[1, -1/f], [0, 1]])
    ef = (ef_jac.T * old * ef_jac).applyfunc(sp.simplify)
    assert_equal(ef, sp.Matrix([[-f, 1], [1, 0]]), "EF metric")
    assert_equal(ef.det(), -1, "EF metric-block determinant")
    assert_equal(ef.inv(), sp.Matrix([[0, 1], [1, f]]), "EF inverse")
    assert_equal(ef.subs(r, rs), sp.Matrix([[0, 1], [1, 0]]),
                 "EF horizon metric-block limit")
    assert_equal(ef.subs(r, rs).det(), -1, "EF horizon determinant")

    # [dτ,dρ] expressed in terms of [dt,dr] on the old chart domain.
    le_forward = sp.Matrix([
        [1, sp.sqrt(rs/r)/f],
        [1, sp.sqrt(r/rs)/f],
    ])
    assert_equal(le_forward.det(), sp.sqrt(r/rs), "Lemaître Jacobian on overlap")
    assert_equal(le_forward[1, 1] - le_forward[0, 1], sp.sqrt(r/rs),
                 "Lemaître coordinate difference")
    le_inverse = le_forward.inv().applyfunc(sp.simplify)
    le = (le_inverse.T * old * le_inverse).applyfunc(sp.simplify)
    assert_equal(le, sp.diag(-1, rs/r), "Lemaître metric")
    assert_equal(le.subs(r, rs), sp.diag(-1, 1), "Lemaître horizon metric")
    assert_equal(le.subs(r, rs).det(), -1, "Lemaître horizon determinant")

    fall = sp.integrate(sp.sqrt(r/rs), (r, 0, rs))
    assert_equal(fall, 2*rs/3, "proper length r_s to zero, E=1")
    dv_dproper = 1/(1+sp.sqrt(rs/r))
    assert_equal(sp.limit(dv_dproper, r, rs), sp.Rational(1, 2),
                 "advanced-time derivative along infaller at horizon")

    # Kruskal relation: -UV=(r/r_s-1)*exp(r/r_s) in exterior.
    # Schwarzschild null block is -f du dv; U=-exp(-u/(2r_s)),
    # V=exp(v/(2r_s)); du=-2r_s dU/U, dv=2r_s dV/V.
    # Transform the coefficient of dU dV using the UV relation.
    uv = -(r/rs-1)*sp.exp(r/rs)
    kruskal_coeff = sp.simplify(4*rs**2*f/uv)
    assert_equal(kruskal_coeff, -4*rs**3*sp.exp(-r/rs)/r,
                 "Kruskal coefficient of dU dV")
    assert_equal(sp.limit(kruskal_coeff, r, rs), -4*rs**2/sp.E,
                 "Kruskal horizon coefficient")


def verify_curvature():
    t, r, th, ph = sp.symbols("t r theta phi", real=True)
    m = sp.symbols("m", positive=True)
    coords = (t, r, th, ph)
    n = 4
    f = 1 - 2*m/r
    g = sp.diag(-f, 1/f, r**2, r**2*sp.sin(th)**2)
    inv = g.inv().applyfunc(sp.simplify)

    christoffel = {}
    for a, b, c in product(range(n), repeat=3):
        value = sum(inv[a, d] * (
            sp.diff(g[d, c], coords[b])
            + sp.diff(g[d, b], coords[c])
            - sp.diff(g[b, c], coords[d])
        ) for d in range(n))/2
        christoffel[a,b,c] = sp.trigsimp(sp.simplify(value))

    # Mixed Riemann R^a_{bcd}; compute only nonzero components.
    riemann = {}
    for a, b, c, d in product(range(n), repeat=4):
        if c == d:
            continue
        if d < c:
            value = -riemann.get((a,b,d,c), 0)
        else:
            value = (
                sp.diff(christoffel[a,b,d],coords[c])
                - sp.diff(christoffel[a,b,c],coords[d])
                + sum(christoffel[a,c,e]*christoffel[e,b,d]
                      - christoffel[a,d,e]*christoffel[e,b,c]
                      for e in range(n))
            )
            value = sp.trigsimp(sp.simplify(value))
        if value != 0:
            riemann[a,b,c,d] = value

    ricci = sp.Matrix(n,n,lambda b,d: sp.trigsimp(sp.simplify(
        sum(riemann.get((a,b,a,d),0) for a in range(n)))))
    assert_equal(ricci, sp.zeros(n), "vacuum Ricci tensor")

    # The metric is diagonal. R_abcd R^abcd = sum [g_aa g^bb g^cc g^dd
    # (R^a_{bcd})^2]. There are no omitted cross terms.
    K = sp.trigsimp(sp.simplify(sum(
        g[a,a]*inv[b,b]*inv[c,c]*inv[d,d]*component**2
        for (a,b,c,d), component in riemann.items()
    )))
    assert_equal(K, 48*m**2/r**6, "Kretschmann scalar from metric")
    assert_equal(K.subs(r,2*m), 3/(4*m**4), "Kretschmann horizon value")
    assert sp.limit(K,r,0,dir="+") == sp.oo
    print("PASS Kretschmann divergence at r -> 0+")


def verify_pressure_example():
    r, m, R, epsilon = sp.symbols("r m R epsilon", positive=True)
    A = sp.sqrt(1-2*m/R)
    B = sp.sqrt(1-2*m*r**2/R**3)
    p = epsilon*(B-A)/(3*A-B)
    assert_equal(p.subs(r,R), 0, "uniform-density pressure at stellar surface")
    assert_equal(p.subs(r,0), epsilon*(1-A)/(3*A-1),
                 "uniform-density central pressure")
    assert_equal((3*A-1).subs(R,9*m/4), 0, "Buchdahl limiting denominator")
    assert_equal((1-A).subs(R,9*m/4), sp.Rational(2,3),
                 "nonzero numerator at limiting compactness")
    # In the uniform-density case m=(4*pi/3)*epsilon*R^3, and mu(r)=m*r^3/R^3.
    eps_uniform = 3*m/(4*sp.pi*R**3)
    mu = m*r**3/R**3
    pp = p.subs(epsilon, eps_uniform)
    rhs = -(eps_uniform+pp)*(mu+4*sp.pi*r**3*pp)/(r*(r-2*mu))
    assert_equal(sp.diff(pp,r), rhs, "uniform-density pressure satisfies TOV")


if __name__ == "__main__":
    verify_coordinates()
    verify_curvature()
    verify_pressure_example()
    print("All symbolic checks passed.")
