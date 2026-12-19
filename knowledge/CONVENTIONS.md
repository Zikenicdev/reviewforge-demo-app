# Repository Coding Conventions

## SEC-001: Parameterized SQL Only
All SQLite queries must use parameter placeholders (`?`). String interpolation or concatenation into SQL statements is prohibited.

## SEC-002: No Dynamic Code Evaluation
Never call `eval`, `exec`, or `compile` on caller-supplied input. Use explicit parsers or allowlisted operators instead.

## BIZ-001: Integer Cents for Money
Store and calculate all monetary values in integer cents (`*_cents: int`). Do not multiply existing cent amounts by `100`.

## LOG-001: Redact Secrets in Audit Logs
Audit and log formatters must redact keys matching `password`, `token`, `secret`, or `api_key`.

## TST-001: Unit Tests Required
Every new module in `src/demo_app/` must include passing `pytest` unit tests under `tests/`.
