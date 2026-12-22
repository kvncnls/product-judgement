"""The full installation includes two unscored roles alongside four UX reviewers."""

REVIEWERS = ("focal", "compass", "flywheel", "soul")
GENERALIST = "product-judgement"
SKILLS = [*REVIEWERS, "signal", GENERALIST]

# Shared scoring scenarios expand only over reviewers. Challenge scenarios
# exercise the first interview turn in the single-response evaluation harness.
EVERYDAY_AND_AUDIT = ("consult", "build", "review", "explore", "audit")
MODES = {
    **{skill: EVERYDAY_AND_AUDIT for skill in REVIEWERS},
    "shared": ("audit", "build"),
    "signal": (*EVERYDAY_AND_AUDIT, "brief", "challenge"),
    GENERALIST: (*EVERYDAY_AND_AUDIT, "design", "challenge"),
}
