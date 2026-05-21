# fregate

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Minimal CLI client for [Ollama](https://ollama.ai/) — refactored as a small Python package instead of a single monolithic script.

## 🚀 Quick Start

```bash
git clone https://github.com/m4rv4x/fregate-refactor.git
cd fregate-refactor

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp config.example.json config.json
python -m fregate
```

You can still launch the compatibility wrapper:

```bash
python client.py
```

## 🏁 CLI usage

```bash
python -m fregate --api-url http://localhost:11434 --model mistral
python -m fregate --config custom.json
python -m fregate ollama.local:11434
```

## ⚙️ Configuration

Priority order:
1. CLI argument: `python -m fregate ollama.local:11434`
2. Environment variable: `OLLAMA_API_URL`
3. `config.json` (`API_URL` or `OLLAMA_API_URL`)
4. Default: `http://localhost:11434`

Example `config.json`:

```json
{
  "API_URL": "http://localhost:11434"
}
```

Example `.env` value:

```bash
OLLAMA_API_URL=http://localhost:11434
```

## 🧱 Internal structure

- `fregate/config.py` — config loading and URL normalization
- `fregate/cli.py` — model selection and terminal helpers
- `fregate/ollama_client.py` — Ollama HTTP / streaming helpers
- `fregate/main.py` — interactive application entrypoint
- `client.py` — backward-compatible launcher

## ✅ Tests

```bash
python3 -m unittest tests/test_refactor.py -v
```

## 📄 License

[MIT](LICENSE) © [marvax](https://github.com/m4rv4x)
