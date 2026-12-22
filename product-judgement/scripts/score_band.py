#!/usr/bin/env python3
"""Deterministic Product Judgement score-band calculator.

The module has no project dependencies so it can be copied into an installed
Skill and used on its own.  A complete scorecard returns one of ``BANDS``;
an incomplete scorecard returns ``None`` and therefore has no total or band.
"""

from __future__ import annotations

import argparse
import sys


DIMENSIONS = {
    "focal": ["Information Architecture", "Progressive Disclosure", "Visual Hierarchy"],
    "compass": ["Orientation", "Path Economy", "Continuity"],
    "flywheel": ["Trust", "Activation", "Value Realization", "Relationship"],
    "soul": ["Placement", "Proportion", "Character"],
}
BANDS = ("Broken", "Significant rework", "Solid", "Excellent")


def _dimensions_for(skill):
    """Return the dimensions for a scored Skill, rejecting composites."""

    if type(skill) is not str or skill not in DIMENSIONS:
        expected = ", ".join(DIMENSIONS)
        raise ValueError(f"Unknown scored skill {skill!r}; expected one of {expected}")
    return DIMENSIONS[skill]


def band_for(skill, scores, *, comprehension_failed=False):
    """Return the exact score band, or ``None`` when any score is unevaluable.

    Every component must reach 3 for ``Solid`` or better.  The 0 and exact
    1.5-average rules are evaluated before the weaker-component rule, and a
    comprehension failure caps an otherwise ``Excellent`` Focal score at
    ``Solid``.
    """

    dimensions = _dimensions_for(skill)
    if not isinstance(scores, list) or len(scores) != len(dimensions):
        raise ValueError(f"Expected one rating for each {skill} dimension")
    if type(comprehension_failed) is not bool:
        raise ValueError("comprehension_failed must be a boolean")
    for value in scores:
        if value is not None and (type(value) is not int or not 0 <= value <= 4):
            raise ValueError(f"Expected an integer from 0 to 4 or null, got {value!r}")
    if any(value is None for value in scores):
        return None

    average = sum(scores) / len(scores)
    if 0 in scores or average <= 1.5:
        return "Broken"
    if min(scores) < 3:
        return "Significant rework"
    if average < 3.5 or (skill == "focal" and comprehension_failed):
        return "Solid"
    return "Excellent"


def _parse_score(token):
    """Parse one strict CLI score token into an integer or ``None``."""

    if token in ("NE", "N/E"):
        return None
    if len(token) == 1 and token in "01234":
        return ord(token) - ord("0")
    raise ValueError(f"Invalid score {token!r}; use an integer from 0 to 4 or NE")


def _parser():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("skill", help="focal, compass, flywheel, or soul")
    parser.add_argument("scores", nargs="+", metavar="SCORE", help="0–4 or NE for each dimension")
    parser.add_argument(
        "--comprehension-failed",
        action="store_true",
        help="cap an otherwise Excellent Focal result at Solid",
    )
    return parser


def main(argv=None):
    """Run the score calculator CLI and return its process status."""

    parser = _parser()
    args = parser.parse_args(argv)
    try:
        dimensions = _dimensions_for(args.skill)
        if args.comprehension_failed and args.skill != "focal":
            raise ValueError("--comprehension-failed is only valid for focal")
        if len(args.scores) != len(dimensions):
            raise ValueError(f"Expected {len(dimensions)} scores for {args.skill}")
        scores = [_parse_score(token) for token in args.scores]
        band = band_for(args.skill, scores, comprehension_failed=args.comprehension_failed)
    except ValueError as error:
        parser.error(str(error))
    print("N/E" if band is None else band)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
