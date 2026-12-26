"""Exact local checks of the geometric data in PC-10304. No analytic trace assumptions are tested."""
from fractions import Fraction as F
from itertools import permutations
from math import prod


def determinant(matrix):
    size = len(matrix)
    total = F(0)
    for order in permutations(range(size)):
        inversions = sum(i > j for k, i in enumerate(order) for j in order[k + 1:])
        total += (-1) ** inversions * prod(matrix[i][order[i]] for i in range(size))
    return total


def scaled_hessian(curvatures):
    # Vertices are (x, sqrt(3)y), with tangent (-sqrt(3)y,x).
    # Differentiate each Euclidean chord, then divide by sqrt(3)/4.
    vertices = ((F(1), F(0)), (F(-1, 2), F(1, 2)), (F(-1, 2), F(-1, 2)))
    result = [[F(0)] * 3 for _ in range(3)]
    for i, j in ((0, 1), (1, 2), (2, 0)):
        x, y = vertices[i]
        X, Y = vertices[j]
        dx, dy = x - X, y - Y
        assert dx**2 + 3 * dy**2 == 3
        tangential_i = -dx * y + dy * x
        tangential_j = -dx * Y + dy * X
        assert abs(tangential_i) == abs(tangential_j) == F(1, 2)
        result[i][i] += F(4, 3) * (1 - tangential_i**2 - curvatures[i] * (dx * x + 3 * dy * y))
        result[j][j] += F(4, 3) * (1 - tangential_j**2 + curvatures[j] * (dx * X + 3 * dy * Y))
        result[i][j] = result[j][i] = F(4, 3) * (-x * X - 3 * y * Y + tangential_i * tangential_j)
        assert result[i][j] == 1
    return result


curvature_data = (
    (F(1), F(1), F(49, 48)),
    (F(1), F(1), F(47, 48)),
    (F(1, 8), F(1, 8), F(7, 20)),
    (F(1, 8), F(1, 8), F(1, 4)),
)
phase_sum = 0j
for r, curvatures in enumerate(curvature_data):
    assert min(curvatures) > 0 and max(abs(1 - k) for k in curvatures) <= F(7, 8)
    matrix = scaled_hessian(curvatures)
    for order in permutations(range(3)):
        hessian = [[matrix[i][j] for j in order] for i in order]
        minors = [determinant([row[:n] for row in hessian[:n]]) for n in range(4)]
        assert all(minors)
        positive_count = sum(a * b > 0 for a, b in zip(minors, minors[1:]))
        assert positive_count == r and abs(minors[3]) == F(1, 4)
        phase_sum += (1j) ** positive_count
        # Linearize reflection as the Jacobi recurrence on pairs of consecutive displacements.
        a, b, c, d = 1, 0, 0, 1
        for i in range(3):
            diagonal = hessian[i][i]
            a, b, c, d = -diagonal * a - c, -diagonal * b - d, a, b
        assert a * d - b * c == 1 and 2 - a - d == minors[3]
    inverse_33 = determinant([row[:2] for row in matrix[:2]]) / determinant(matrix)
    assert inverse_33 == (-12, 12, -5, 5)[r]
    print(f"T{r}  det(M)={determinant(matrix)}  positive={r}  (M^-1)_33={inverse_33}")
assert phase_sum == 0
print("Checked all 24 marked orderings and exact leading phase cancellation.")
