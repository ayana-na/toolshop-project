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

For Microsoft Edge, run `pytest -m smoke --browser edge`. Use `--browser chrome` or `--browser firefox` for the other browsers. Logs are in `logs/`; failed test screenshots are saved under `reports/screenshots/`. CI runs smoke tests on Chrome and Firefox.

## Layout

- `config/`: URL and login settings
- `core/`: browser setup and logging
- `pages/`: page objects and shared waits
- `data/`: test cases
- `tests/`: browser tests
- `conftest.py`: fixtures and failure screenshots

## Flaky elements

The catalog can re-render after a search or sort.
A previously located element may become stale during that update.
The base page retries stale element operations up to three times.
Catalog name reads now run inside that retry.
Sorting checks wait for the displayed values to be ordered.

## How I used AI

AI helped review the checkout flow, catalog assertions and CI browser matrix. The checkout review identified the missing login step and the need to verify order confirmation. The catalog review identified empty search results and sorting assertions that only checked the selected option. The CI review identified the missing Chrome job. Record your three actual prompts and the changes you personally made before submission. Add screenshots of a passing report and a green CI run after verifying them.

## API and test documentation

Run `pytest -m api` for REST API checks. Set `TOOLSHOP_API_URL` to the API root (CI uses http://localhost:8091). The default is the public API. Full regression includes API checks.

See [Test strategy](TEST_STRATEGY.md) and [Bug tracking](BUG_REPORTS.md). No confirmed product bugs are claimed. The CI run and downloadable reports provide execution evidence.

## CI execution evidence

[Successful GitHub Actions run #47](https://github.com/ayana-na/toolshop-project/actions/runs/53153903810) completed in 2m 30s with four successful jobs and four artifacts.

![CI result summary](docs/ci-summary.svg)

The graphic is a summary of the run, not a screenshot. Open the run to view the original job logs and download the HTML and JUnit reports.
