import tempfile
import unittest
from pathlib import Path


class ConfigBehaviorTests(unittest.TestCase):
    def test_load_settings_prefers_env_over_file_and_normalizes_base_url(self):
        from fregate.config import load_settings

        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = Path(tmpdir) / "config.json"
            config_path.write_text('{"API_URL": "localhost"}', encoding="utf-8")

            settings = load_settings(
                config_path=config_path,
                env={"OLLAMA_API_URL": "127.0.0.1:11434"},
                cli_url=None,
            )

            self.assertEqual(settings.base_url, "http://127.0.0.1:11434")

    def test_load_settings_uses_cli_override_first(self):
        from fregate.config import load_settings

        settings = load_settings(
            config_path=Path("does-not-matter.json"),
            env={"OLLAMA_API_URL": "http://env-host:11434"},
            cli_url="ollama.local:22434",
        )

        self.assertEqual(settings.base_url, "http://ollama.local:22434")


class ModelSelectionTests(unittest.TestCase):
    def test_choose_model_retries_until_valid_index(self):
        from fregate.cli import choose_model

        prompts = []

        def fake_input(message: str) -> str:
            prompts.append(message)
            return ["x", "9", "2"][len(prompts) - 1]

        selected = choose_model(
            [{"name": "tiny"}, {"name": "mistral"}],
            read_input=fake_input,
            write_output=lambda _: None,
        )

        self.assertEqual(selected, "mistral")
        self.assertEqual(len(prompts), 3)

    def test_resolve_model_uses_named_model_without_prompting(self):
        from fregate.cli import resolve_model

        selected = resolve_model(
            [{"name": "tiny"}, {"name": "mistral"}],
            requested_model="mistral",
            read_input=lambda _: self.fail("interactive prompt should not be used"),
            write_output=lambda _: None,
        )

        self.assertEqual(selected, "mistral")


class ArgumentParsingTests(unittest.TestCase):
    def test_parse_args_supports_named_flags(self):
        from fregate.main import parse_args

        args = parse_args(
            ["--api-url", "ollama.local:11434", "--model", "mistral", "--config", "custom.json"]
        )

        self.assertEqual(args.api_url, "ollama.local:11434")
        self.assertEqual(args.model, "mistral")
        self.assertEqual(args.config, "custom.json")


class EndpointTests(unittest.TestCase):
    def test_tags_url_joins_cleanly(self):
        from fregate.ollama_client import build_url

        self.assertEqual(
            build_url("http://localhost:11434/", "/api/tags"),
            "http://localhost:11434/api/tags",
        )


if __name__ == "__main__":
    unittest.main()
