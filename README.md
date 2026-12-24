# Toolshop Web Automation

Selenium and pytest framework for the Practice Software Testing Toolshop.

## Setup

Install Python 3.12 and Chrome, Firefox or Microsoft Edge.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows activate with `.venv\Scripts\activate`. Selenium Manager handles drivers. The shared demo login is the default; override with `TOOLSHOP_EMAIL` and `TOOLSHOP_PASSWORD` if needed.

## Test environment

The public demo may show a Cloudflare verification page on GitHub-hosted runners. If it does, the browser tests cannot reach Toolshop. Use an authorized local or test deployment instead and set `TOOLSHOP_BASE_URL` to its URL. For CI, the instance must be reachable from the runner. The default is the public demo.

## Run

```bash
pytest -m smoke --headless -n 2 --html=reports/report.html --self-contained-html --junitxml=reports/junit.xml
pytest -m regression --browser firefox --headless -n 2
```

For Microsoft Edge, run `pytest -m smoke --browser edge`. Use `--browser chrome` or `--browser firefox` for the other browsers. Logs are in `logs/`; failed test screenshots are saved under `reports/screenshots/`. CI runs smoke tests on both browsers.

## Layout

- `config/`: URL and login settings
- `core/`: browser setup and logging
- `pages/`: page objects and shared waits
- `data/`: test cases
- `tests/`: browser tests
- `conftest.py`: fixtures and failure screenshots

## Flaky elements

The catalog can re-render after a search or sort. The base page locates elements again on a stale reference, with a maximum of three attempts. Explicit waits handle visibility and clickability.

## How I used AI

AI assisted with the page object structure, parallel reporting and stale element handling. Review this section against your actual prompts and changes before submission.

Add a passing report screenshot and a green CI screenshot after running the suite.
