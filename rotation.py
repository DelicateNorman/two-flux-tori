"""Rotation obstruction using rational Cartesian sample data [x, B, DB].
Assumes each row of DB differentiates one field component.
"""

import json
import sys
from sympy import Matrix, Rational, zeros, eye


def cross(v):
    x, y, z = v
    return Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def rows(x, B, J):
    return J.row_join(cross(B) - J * cross(x))


def has_rotation(M):
    # columns of V are kernel vectors (a,e).
    vs = M.nullspace()
    if not vs:
        return False
    V = Matrix.hstack(*vs)
    E = V[3:, :]
    if E.is_zero_matrix:
        return False
    P = V[:3, :]
    for t in E.nullspace():
        if not (E.T * P * t).is_zero_matrix:
            return True
    idx = list(E.rref()[1])
    Q = P[:, idx].T * E[:, idx]
    H = Q + Q.T
    minors = [H[:k, :k].det() for k in range(1, H.rows + 1)]
    definite = all(q > 0 for q in minors) or all(
        (-1) ** j * q > 0 for j, q in enumerate(minors, 1)
    )
    return not definite


def controls():
    # Harmonic potentials linear/quadratic; this checks symmetry only.
    points = [zeros(3, 1), *eye(3).columnspace()]
    for diag, want in [((1, 2, -3), False), ((1, 1, -2), True), ((0, 0, 0), True)]:
        J = Matrix.diag(*diag)
        u = Matrix([1, 2, 3])
        M = Matrix.vstack(*(rows(x, u + J * x, J) for x in points))
        assert has_rotation(M) == want
        print(
            "affine field",
            diag,
            "kernel dimension",
            6 - M.rank(),
            "rotation survives",
            want,
        )
    for diag, want in [
        ((1, 2, 3), False),
        ((-1, -2, -3), False),
        ((1, -2, 3), True),
        ((1, 2, 0), True),
    ]:
        M = eye(3).row_join(-Matrix.diag(*diag))
        assert has_rotation(M) == want
    # A screw alone, then with a translation orthogonal / parallel to its axis.
    d = eye(6)
    v = d[:, 2] + d[:, 5]
    for W, want in [
        (v, False),
        (v.row_join(d[:, 0]), False),
        (v.row_join(d[:, 2]), True),
        (d[:, :3], False),
    ]:
        M = Matrix.hstack(*W.T.nullspace()).T
        assert has_rotation(M) == want
    print("quadratic-sign, translation and screw controls passed")


def file_test(path):
    def vec(v):
        assert len(v) == 3 and all(type(x) in (int, str) for x in v)
        return Matrix([Rational(x) for x in v])

    with open(path) as fh:
        data = json.load(fh)
    A = []
    for x, b, j in data:
        assert len(j) == 3
        A.append(rows(vec(x), vec(b), Matrix.vstack(*(vec(u).T for u in j))))
    assert A
    M = Matrix.vstack(*A)
    print("sample kernel dimension", 6 - M.rank())
    if has_rotation(M):
        raise SystemExit("inconclusive: a rotation survives these rows")
    print("excludes a rotation if sample values and Jacobians are proved exact")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    if len(sys.argv) == 1:
        controls()
    else:
        file_test(sys.argv[1])
