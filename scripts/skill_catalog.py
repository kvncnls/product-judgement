"""The full installation includes two unscored roles alongside four UX reviewers."""

REVIEWERS = ("focal", "compass", "flywheel", "soul")
SKILLS = [*REVIEWERS, "crux", "product-judgement"]

# Shared scoring scenarios expand only over reviewers. Challenge scenarios
# exercise the first interview turn in the single-response evaluation harness.
MODES = {
    **{skill: ("audit", "build", "consult") for skill in REVIEWERS},
    "shared": ("audit", "build"),
    "crux": ("consult", "challenge", "explore"),
    "product-judgement": ("audit", "design", "explore", "consult", "challenge"),
}
