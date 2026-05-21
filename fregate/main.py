from __future__ import annotations

import os
import sys
import time

from colorama import Fore, Style
from prompt_toolkit import prompt
from prompt_toolkit.history import FileHistory
import requests

from .cli import choose_model, render_models
from .config import load_settings
from .ollama_client import list_models, stream_chat, verify_server


def run(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    cli_url = args[0] if args else None
    settings = load_settings(env=os.environ, cli_url=cli_url)
    history = FileHistory("prompt_history.txt")

    try:
        if not verify_server(settings.base_url):
            print(Fore.RED + "Ollama API is not running." + Style.RESET_ALL)
            return 1
    except requests.RequestException as error:
        print(Fore.RED + f"Error: {error}" + Style.RESET_ALL)
        print(Fore.RED + "Ollama API is not running. Run 'ollama serve &'..." + Style.RESET_ALL)
        return 1

    print(
        Fore.GREEN
        + f"[!] CONNECTED : Ollama API is running @ {settings.base_url}"
        + Style.RESET_ALL
    )

    models = list_models(settings.base_url)
    render_models(models, write_output=lambda message: print(Fore.YELLOW + message + Style.RESET_ALL))
    chosen_model = choose_model(
        models,
        read_input=lambda message: input(Fore.CYAN + message + Style.RESET_ALL),
        write_output=lambda message: print(Fore.RED + message + Style.RESET_ALL),
    )
    print(Fore.YELLOW + f"[*] Using Model {chosen_model}" + Style.RESET_ALL)

    while True:
        user_prompt = prompt("\n>> ", history=history)
        if not user_prompt:
            print(Fore.RED + "[!] Empty prompt" + Style.RESET_ALL)
            continue

        print(Fore.YELLOW + f"[User] {user_prompt}" + Style.RESET_ALL)
        init_time = time.time()
        stream_chat(settings.base_url, chosen_model, user_prompt)
        response_time = round(time.time() - init_time, 2)
        print(f"ResponseTime = {response_time}")
        time.sleep(0.25)


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
