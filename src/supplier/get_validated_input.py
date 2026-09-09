from typing import Tuple

from rich.console import Console


def get_validated_input(console: Console, prompt: str, valid_inputs: Tuple[str]) -> str:
    user_input: str = input(prompt)
    while user_input not in valid_inputs:
        console.print("Invalid input. Please try again.")
        user_input = input(prompt)
    return user_input
