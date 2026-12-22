"""The full installation includes two unscored roles alongside four UX reviewers."""

REVIEWERS = ("focal", "compass", "flywheel", "soul")
GENERALIST = "product-judgement"
SKILLS = [*REVIEWERS, "signal", GENERALIST]

# Shared scoring scenarios expand only over reviewers. Challenge scenarios
# exercise the first interview turn in the single-response evaluation harness.
MODES = {
    **{skill: ("audit", "build", "consult") for skill in REVIEWERS},
    "soul": ("audit", "build", "consult", "explore", "review"),
    "shared": ("audit", "build"),
    "signal": ("brief", "consult", "challenge", "explore"),
    GENERALIST: ("audit", "design", "explore", "consult", "challenge"),
}
