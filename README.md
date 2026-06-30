# sprig-e2e-testbed

A tiny TypeScript scheduling/reminder toolkit: format clock times, clamp snooze lengths,
decide whether a reminder is due, name weekdays. Pure functions, no I/O, fully tested.

This repo exists as a **second, independent testbed for SprigAgent** — a deliberately
different domain from `sprig-demo` (which is invoicing). Its `CLAUDE.md`, `GEMINI.md`, and
`AGENTS.md` are an intentional mix of clean and messy so the agent has real context to prune,
and `.sprigagent/` holds a frozen eval suite that *discriminates*: a safe prune keeps every
task green, the load-bearing prune breaks two. The application code itself is incidental.

The load-bearing rule is a **deciseconds** units convention (see CLAUDE.md `## Time units`):
all durations are tenths of a second; multiply by 100 for milliseconds. A model cannot guess
it from the code, so removing it breaks tasks 001/002 even under a real model — that is the
REJECT case.

## Quickstart
```bash
npm install
npm start        # prints a sample scheduling summary
npm test         # runs the baseline suite (8 tests, always green)
npm run typecheck
npm run lint
```

## Layout
- `src/` — `clock`, `duration`, `reminder`, `calendar`, `index`. Each module ships one real,
  tested helper plus one throwing stub that the eval tasks implement.
- `tests/` — baseline suite (always green).
- `.sprigagent/tasks/<id>/` — frozen eval suite (one dir per task: `task.md`, hidden
  `test.test.ts`, `task.json`) that SprigAgent runs to prove a prune is safe.
- `.sprigagent/fixtures/<id>/{reference,naive}.patch` — deterministic stub-agent patches that
  let the offline run reproduce the eval without a model (see below).
- `.sprigagent/vitest.eval.config.ts` — runner config for the task tests.
- `.sprigagent/PLANTED-ISSUES.md` — the answer key (human-only; SprigAgent never reads it).
- `scripts/sprig_e2e.py` — a read-only SprigAgent harness driver for this repo.

## How SprigAgent uses the eval suite
For a candidate prune, the Eval-Runner copies the repo, has the coding agent attempt each task
(it sees only `task.md`, never the test), then runs the paired hidden test:
```bash
npx vitest run --config .sprigagent/vitest.eval.config.ts \
  .sprigagent/tasks/001-snooze-until/test.test.ts
```
Pass rate with the full context vs. the pruned context is the evidence: quality must hold and
token cost must drop for a prune to be surfaced.

## Validating this testbed against SprigAgent (offline, read-only)
SprigAgent's default stub driver and replay cache are keyed to `sprig-demo` (its bundled
fixtures only cover sprig-demo's task ids; its replay cache hashes sprig-demo's exact files).
This repo therefore ships its own offline harness driver that plugs into SprigAgent's public
`AgentDriver` seam **without modifying SprigAgent**:
```bash
# uses SprigAgent's editable install, read-only; never writes into the SprigAgent repo
~/SprigAgent/.venv/bin/python scripts/sprig_e2e.py
```
It runs the real `discover` / `evaluate` / `orchestrate` against this repo and prints:
discovery vs. the answer key, the ACCEPT (style strip) and REJECT (time-units strip) verdicts,
and the AGENTS.md security BLOCK with the SSN redacted.

> The stub run validates the **mechanism**. Because the content is new, the replay cache
> misses (expected); a single **live Vertex sweep** is what proves the deciseconds REJECT is
> model-robust rather than a fixture artifact. Any number cited elsewhere must come from a
> real logged run.
