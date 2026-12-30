import math
import career_math as cm

SKILLS, CAREERS = cm.load_profiles()
S = [8, 9, 6, 7, 8, 5]


def test_match_values():
    assert round(cm.match_percent(S, CAREERS["Data Scientist"]), 2) == 86.46
    assert round(cm.match_percent(S, CAREERS["Software Engineer"]), 2) == 87.09
    assert cm.rank_careers([9, 8, 7, 6, 9, 5], CAREERS)[0][0] == "Software Engineer"


def test_basis_rebuilds_vector():
    assert cm.linear_combination(S, cm.basis(6)) == S


def test_worked_quadratic():
    # current 6, target 10, other squared differences 5, desired 90%
    r = cm.solve_improvement([6, 2, 1, 0, 0, 0], [10, 0, 0, 0, 0, 0], 0, 90)
    assert math.isclose(r["roots"][0], 3) and math.isclose(r["roots"][1], 5)
    assert math.isclose(r["x"], 3) and r["whole_rating"] == 9
    assert cm.solve_improvement([6, 2, 1, 0, 0, 0], [10, 0, 0, 0, 0, 0], 0, 95)["status"] == "no_real_roots"


def test_solver_is_consistent_everywhere():
    import random
    rng = random.Random(1)
    for _ in range(3000):
        s = [rng.randint(0, 10) for _ in range(6)]
        c = rng.choice(list(CAREERS.values()))
        i, want = rng.randrange(6), rng.randint(50, 100)
        r = cm.solve_improvement(s, c, i, want)
        reachable = [v for v in range(s[i], 11)
                     if cm.match_percent(s[:i] + [v] + s[i + 1:], c) >= want - 1e-7]
        if r["status"] == "ok":
            new = s[:i] + [s[i] + r["x"]] + s[i + 1:]
            assert cm.match_percent(new, c) >= want - 1e-6
            assert r["whole_rating"] == (reachable[0] if reachable else None)
        elif r["status"] != "already_met":
            assert not reachable
        plan = cm.improvement_plan(s, c, want)
        if plan:
            assert cm.match_percent(plan, c) >= want - 1e-7 and max(plan) <= 10
