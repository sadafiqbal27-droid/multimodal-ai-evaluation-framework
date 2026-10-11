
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

      
def generate_weighted_rubric(prompt):
    """Generate rubric criteria with equal weights totaling 100."""

    questions = generate_basic_rubric(prompt)

    if not questions:
        return []

    weight = 100 / len(questions)

    weighted_rubric = []

    for question in questions:
        criterion = {
            "name": question,
            "weight": weight
        }

        weighted_rubric.append(criterion)

    return weighted_rubric
