"""
Multimodal AI Evaluation Framework (MAEF)
Main Entry Point

Author: Sadaf Iqbal
"""

from core.cli import (
    display_header,
    display_menu,
    get_user_choice,
    collect_evaluation_inputs,
)

from core.task_manager import get_task_name
from criteria.rubric_generator import (
    generate_basic_rubric,
    generate_weighted_rubric,
)


def main():
    display_header()
    display_menu()

    
    while True:
        choice = get_user_choice()
        task_name = get_task_name(choice)

        if task_name is None:
            print("\nInvalid option. Please choose a number between 0 and 6.")
        else:
            print(f"\nSelected Task: {task_name}")
            break

    evaluation_inputs = collect_evaluation_inputs()

    print("\nEvaluation input collected successfully.")
    print(evaluation_inputs)

    rubric = generate_basic_rubric(evaluation_inputs["original_prompt"])

    print("\nGenerated Evaluation Rubric:")

    for number, criterion in enumerate(rubric, start=1):
        print(f"{number}. {criterion}")

    weighted_rubric = generate_weighted_rubric(
        evaluation_inputs["original_prompt"]
    )

    print("\nWeighted Evaluation Rubric:")

    for number, criterion in enumerate(weighted_rubric, start=1):
        print(f"{number}. {criterion['name']} — Weight: {criterion['weight']:.2f}")

    print("\nThank you for using MAEF.")


if __name__ == "__main__":
    main()
