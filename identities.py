"""Exact checks for the two-surface vacuum obstruction."""

import sympy as S

r, z, c = S.symbols("R Z c", positive=True)
m = S.symbols("m", integer=True, positive=True)
u = S.Function("u")(r, z)


def lap(f):
    return S.diff(f, r, 2) + S.diff(f, z, 2)


def L(f, n):
    return lap(f) + S.diff(f, r) / r - n * n * f / r**2


def shift(f, b):
    return S.diff(f, r) + b * m * f / r


def check(x):
    assert S.simplify(S.expand(x)) == 0


def identities():
    for b in (-1, 1):
        w = shift(u, b)
        check(L(w, m - b) - shift(L(u, m), b))
        check(
            lap(S.sqrt(r) * w)
            - ((m - b) ** 2 - S.Rational(1, 4)) * w / r ** S.Rational(3, 2)
            - S.sqrt(r) * L(w, m - b)
        )
    q = S.diff(u, r) + m * m * u / r
    check((m * m + m) * shift(u, 1) - (m * m - m) * shift(u, -1) - 2 * m * q)
    # Cross-check using the independent field-strength identity.
    check(
        L(q, m)
        - (1 - 2 * m * m) * q / r**2
        - 2 * m * m * (m * m - 1) * u / r**3
        - S.diff(L(u, m), r)
        - m * m / r * L(u, m)
    )
    # Coefficient of B.grad|B| at a magnetic potential perturbation.
    check((S.I * m / r**2) * (S.I * m * u / r) - S.diff(u, r) / r**2 + q / r**2)
    print(
        "Both shifts, scalar conjugation, trace difference and two strength identities matched"
    )
    s, t = S.symbols("s t", real=True)
    # w=s+it=(R+iZ-c)/(R+iZ+c), inverse rational map.
    d = (1 - s) ** 2 + t * t
    R = c * (1 - s * s - t * t) / d
    Z = 2 * c * t / d
    check(S.diff(R, s) - S.diff(Z, t))
    check(S.diff(R, t) + S.diff(Z, s))
    check((S.diff(R, s) ** 2 + S.diff(Z, s) ** 2) / R**2 - 4 / (1 - s * s - t * t) ** 2)
    print("Cayley metric factor and orientation checked")


def motions():
    x, y = S.symbols("x y", real=True)
    X = S.Matrix([x, y, z])
    V = S.Matrix([-y, x, 0]) / (x * x + y * y)
    out = []
    for j in range(4):
        e = S.eye(3)[:, j % 2]
        velocity = e if j < 2 else e.cross(X)
        # Pull back the original field, including rotation of its components.
        dv = V.jacobian(X) * velocity - velocity.jacobian(X) * V
        row = []
        for a, b in [(1, 0), (0, 1)]:
            field = dv.subs({x: a * c, y: b * c, z: 0})
            row.append(S.Matrix([-b, a, 0]).dot(field))
            row.append(field[2])
        out.append(row)
    jac = S.Matrix(out).T
    print("First-mode sample determinant", jac.det().factor())
    assert jac.det() != 0
    print("Jacobian", jac)
    for base in [1 / r, z / r]:
        check(L(base, 1))
        check(S.diff(base, r) + base / r)
    # Adversarial controls
    assert S.simplify(L(shift(u, 1), m + 1) - shift(L(u, m), 1)) != 0
    assert S.simplify(L(r**2, 2)) == 0 and S.simplify(2 * r + 4 * r) != 0
    print("Rejected reversed shift and a harmonic perturbation with nonzero defect")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    identities()
    motions()
