"""The full installation includes two unscored roles alongside four UX reviewers."""

REVIEWERS = ("focal", "compass", "flywheel", "soul")
SKILLS = [*REVIEWERS, "signal", "shape"]

# Shared scoring scenarios expand only over reviewers. Challenge scenarios
# exercise the first interview turn in the single-response evaluation harness.
MODES = {
    **{skill: ("audit", "build", "consult") for skill in REVIEWERS},
    "soul": ("audit", "build", "consult", "explore", "review"),
    "shared": ("audit", "build"),
    "signal": ("brief", "consult", "challenge", "explore"),
    "shape": ("audit", "design", "explore", "consult", "challenge"),
}
