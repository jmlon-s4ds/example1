# AGENTS.md

## Cursor Cloud specific instructions

This is a Python Flask chatbot application (`example1`). The project uses:

- **Python 3.12+** (system Python)
- **Flask** for the web server
- **pytest** for testing
- **ruff** for linting

### Running the application

```bash
python3 -m chatbot.app
```

The development server starts on `http://localhost:5000` with debug mode enabled.

### Key commands

| Task | Command |
|------|---------|
| Install deps | `pip install -e .` |
| Run app | `python3 -m chatbot.app` |
| Run tests | `pytest -v` |
| Lint | `ruff check .` |
| Lint fix | `ruff check --fix .` |

### Notes

- The project is installed in editable mode (`pip install -e .`). Changes to Python files are picked up automatically by Flask's debug reloader.
- `python` is not available in the VM; always use `python3`.
- pip installs go to `~/.local/bin` which may not be on PATH by default. Add it with `export PATH="$HOME/.local/bin:$PATH"` if needed.
- Templates live in `/workspace/templates/` and static files in `/workspace/static/` (configured via Flask app constructor, not the default location inside the package).
