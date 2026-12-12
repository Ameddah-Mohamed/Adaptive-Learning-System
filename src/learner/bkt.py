"""
Bayesian Knowledge Tracing (Corbett & Anderson, 1995).

Each chapter has a hidden binary state: the student knows it or not.
P(L) is the probability they know it. After each observed answer:

    correct:  P(L | obs) = P(L)(1 - S) / [ P(L)(1 - S) + (1 - P(L)) G ]
    wrong:    P(L | obs) = P(L) S       / [ P(L) S       + (1 - P(L)) (1 - G) ]
    learning: P(L_next)  = P(L | obs) + (1 - P(L | obs)) T

    P(L0)  prior: chance the student already knows the chapter
    T      transit: chance of learning it from one practice opportunity
    S      slip: chance of a wrong answer although the chapter is known
    G      guess: chance of a right answer although it is not known

Slip and guess depend on item difficulty: an easy item is easier to guess,
and a hard item is easier to get wrong by a slip. So a correct answer to a
hard item is stronger evidence of knowledge than a correct answer to an easy
one, and a wrong answer to an easy item is stronger evidence against it.

Partial credit (code tests passed, rubric percentage) is treated as soft
evidence: the posterior is the credit-weighted mix of the "correct" and
"wrong" posteriors, so credit 1.0 and 0.0 reduce to the two rules above.
"""

from dataclasses import dataclass
from typing import Dict

P_INIT = 0.25       # P(L0)
P_TRANSIT = 0.10    # T

# Difficulty -> (slip, guess)
SLIP_GUESS: Dict[str, tuple] = {
    "beginner": (0.05, 0.30),
    "intermediate": (0.10, 0.20),
    "advanced": (0.15, 0.10),
}
DEFAULT_DIFFICULTY = "intermediate"

# Probabilities are kept away from 0 and 1 so one answer can always move them.
P_MIN, P_MAX = 0.001, 0.999

MASTERED = 0.95     # usual BKT threshold for "mastered"
UNLOCK = 0.70       # every prerequisite at or above this unlocks a chapter


@dataclass(frozen=True)
class BKTParams:
    slip: float
    guess: float
    transit: float = P_TRANSIT


def params_for(difficulty: str = DEFAULT_DIFFICULTY) -> BKTParams:
    slip, guess = SLIP_GUESS.get((difficulty or "").lower(), SLIP_GUESS[DEFAULT_DIFFICULTY])
    return BKTParams(slip=slip, guess=guess)


def _clamp(p: float) -> float:
    return min(P_MAX, max(P_MIN, p))


def posterior(p_known: float, correct: bool, params: BKTParams) -> float:
    """P(L | observation), before the learning step."""
    s, g = params.slip, params.guess
    if correct:
        num = p_known * (1 - s)
        den = num + (1 - p_known) * g
    else:
        num = p_known * s
        den = num + (1 - p_known) * (1 - g)
    return num / den if den > 0 else p_known


def update(p_known: float, credit: float, params: BKTParams) -> float:
    """
    One BKT step. `credit` is in [0, 1]: 1 = correct, 0 = wrong, anything in
    between is partial credit. Returns the new P(L) after the learning step.
    """
    credit = min(1.0, max(0.0, float(credit)))
    p_known = _clamp(p_known)
    post = credit * posterior(p_known, True, params) + (1 - credit) * posterior(p_known, False, params)
    return _clamp(post + (1 - post) * params.transit)


def difficulty_for(p_known: float) -> str:
    """Item difficulty that suits the current mastery level."""
    if p_known < 0.40:
        return "beginner"
    if p_known < 0.75:
        return "intermediate"
    return "advanced"
