
"""
Rubric Generator Module

Creates simple evaluation criteria from a user prompt.
"""


def generate_basic_rubric(prompt):
    """Generate evaluation questions based on keywords in the prompt."""

    rubric = []

    prompt_lower = prompt.lower()

    if "realistic" in prompt_lower:
        rubric.append("Does the image look realistic?")

    if "field" in prompt_lower:
        rubric.append("Is a field shown?")

    if "tree" in prompt_lower:
        rubric.append("Are trees visible?")

    if "horse" in prompt_lower:
        rubric.append("Are horses visible?")

    if "black cloud" in prompt_lower:
        rubric.append("Are black clouds visible?")

    return rubric
