from __future__ import annotations

from typing import Callable, Sequence


def choose_model(
    models: Sequence[dict[str, str]],
    read_input: Callable[[str], str] = input,
    write_output: Callable[[str], None] = print,
) -> str:
    if not models:
        raise ValueError("No Ollama models are available")

    while True:
        chosen_model_index = read_input("Enter the index of the chosen model: ")
        if chosen_model_index.isdigit():
            selected_index = int(chosen_model_index) - 1
            if 0 <= selected_index < len(models):
                return models[selected_index]["name"]
        write_output(f"Invalid index {chosen_model_index}. Please enter a valid index.")


def render_models(models: Sequence[dict[str, str]], write_output=print) -> None:
    write_output("Available Models:")
    for index, model in enumerate(models, start=1):
        write_output(f"{index}. {model['name']}")
