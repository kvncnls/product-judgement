"""The full installation includes two unscored roles alongside four UX reviewers."""

REVIEWERS = ("focal", "compass", "flywheel", "soul")
SKILLS = [*REVIEWERS, "crux", "weave"]

# Shared scoring scenarios expand only over reviewers. Challenge scenarios
# exercise the first interview turn in the single-response evaluation harness.
MODES = {
    **{skill: ("audit", "build", "consult") for skill in REVIEWERS},
    "shared": ("audit", "build"),
    "crux": ("consult", "challenge", "explore"),
    "weave": ("audit", "design", "explore", "consult", "challenge"),
}
