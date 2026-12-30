"""The mathematics behind CareerMatch. No matrices are used."""
import json
import math
from pathlib import Path

MAX_RATING = 10
EPS = 1e-9


def load_profiles(path=Path(__file__).with_name("careers.json")):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data["skills"], data["careers"]


# Module 1: scalars and vectors
def distance(s, c):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(s, c, strict=True)))


def match_percent(s, c):
    return 100 * (1 - distance(s, c) / (MAX_RATING * math.sqrt(len(s))))


def rank_careers(s, careers):
    results = [(name, match_percent(s, c)) for name, c in careers.items()]
    return sorted(results, key=lambda r: r[1], reverse=True)


# Module 2: basis, dimension, linear combination
def basis(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def linear_combination(coefficients, vectors):
    return [sum(k * v[i] for k, v in zip(coefficients, vectors)) for i in range(len(vectors[0]))]


def skill_gaps(s, c):
    return [max(0, need - have) for have, need in zip(s, c)]


# Module 7: theory of equations
def allowed_square_distance(desired, n):
    """Largest d^2 that still gives a match of at least `desired` percent."""
    return ((1 - desired / 100) * MAX_RATING * math.sqrt(n)) ** 2


def solve_improvement(s, c, i, desired):
    """Improve only skill i by x:  (g - x)^2 + R = D, i.e. x^2 - 2g x + (g^2 + R - D) = 0."""
    g = c[i] - s[i]
    rest = sum((a - b) ** 2 for k, (a, b) in enumerate(zip(s, c)) if k != i)
    limit = allowed_square_distance(desired, len(s))
    b, k = -2 * g, g * g + rest - limit
    disc = b * b - 4 * k
    if abs(disc) < EPS:
        disc = 0.0  # avoid showing -0.000 for a repeated root
    result = {"g": g, "rest": rest, "limit": limit, "b": b, "c": k,
              "discriminant": disc, "roots": None, "x": None, "whole_rating": None}

    if disc >= -EPS:
        half = math.sqrt(max(disc, 0)) / 2
        result["roots"] = (g - half, g + half)

    if match_percent(s, c) >= desired - EPS:
        result["status"] = "already_met"
        return result
    if result["roots"] is None:
        result["status"] = "no_real_roots"
        return result

    low, high = result["roots"]
    headroom = MAX_RATING - s[i]
    # Any x between the roots reaches the target. We need 0 <= x <= headroom.
    if high < -EPS or low > headroom + EPS:
        result["status"] = "out_of_range"
        return result
    x = max(low, 0.0)
    result.update(status="ok", x=x)
    whole = math.ceil(s[i] + x - EPS)
    if whole <= MAX_RATING and whole - s[i] <= high + EPS:
        result["whole_rating"] = whole
    return result


def improvement_plan(s, c, desired):
    """Raise the biggest remaining gap by 1 point at a time until the target is met."""
    now = list(s)
    while match_percent(now, c) < desired - EPS:
        gaps = skill_gaps(now, c)
        if max(gaps) == 0:
            return None  # extra points above the profile are what keep the score down
        i = gaps.index(max(gaps))
        now[i] = min(now[i] + 1, c[i])
    return now
