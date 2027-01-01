# Test strategy

## Scope
Toolshop sprint 5 storefront and REST API. UI checks use Selenium and pytest; API checks use requests and pytest. CI runs against an isolated, seeded Docker deployment.

## Priorities
P1: essential customer journey and availability.
P2: validation, sorting, calculations and negative paths.
P3: reserved for future low-risk cosmetic checks; no P3 coverage is claimed.

## Coverage
| Area | Cases | Priority |
|---|---|---|
| Login | valid and invalid credentials | P1/P2 |
| Catalog | list, details, search, name and price sorting | P1/P2 |
| Cart | add item, total, quantity change | P1/P2 |
| Checkout | address, cash on delivery, order confirmation | P1 |
| API | product list and response fields, brands, categories | P1/P2 |
| API | price sorting both directions, invalid cart quantity | P2 |

## Edge cases and gaps
Invalid login and zero cart quantity are covered. Empty search, boundary quantities, out-of-stock products, payment failure and authorization need additional coverage. Browser and API tests are not exhaustive.

## Execution
Run `pytest -m smoke --headless --browser chrome` for UI smoke, and `pytest -m api` for API checks. Set TOOLSHOP_BASE_URL and TOOLSHOP_API_URL to the same test deployment. Run the full suite with `pytest --headless -n 0` to avoid shared UI cart conflicts. CI runs Chrome and Firefox smoke and regression against separate seeded instances.

## Entry and exit
Start when the test deployment is reachable and seeded. Exit when all required jobs pass; investigate failures and record reproducible defects before release. A green run does not prove absence of defects.

## Evidence and defects
CI uploads HTML and JUnit reports and logs. Failed UI tests also capture screenshots. Record confirmed defects with steps, expected and actual results, environment and evidence; link the issue from the report or this document. No confirmed application defects are claimed here.
