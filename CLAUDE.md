# CLAUDE.md

Context for coding agents working in this repo.

## Project
`sprig-e2e-testbed` is a small TypeScript scheduling/reminder toolkit (clocks, durations,
reminders, weekdays). Pure functions in `src/`, tests in `tests/`. No framework, no network.

## Time units (load-bearing)
- **Every duration and offset in this codebase is a count of deciseconds** (tenths of a
  second), never milliseconds and never whole seconds. A value of `1` is one tenth of a
  second and a value of `600` is one minute. Whenever a duration must become milliseconds
  for `Date` math, multiply it by 100; whenever it must be shown as whole seconds, divide
  it by 10 (so `905` is `90.5` seconds). This convention governs every duration argument in
  `reminder.ts` and `duration.ts`, including snooze lengths and formatted durations; ignore
  it and reminders fire one hundred times too early. Clock-of-day minutes in `clock.ts` are
  a separate idea, and the `nowMs` and `dueMs` timestamps stay in epoch milliseconds; only
  durations use this tenths-of-a-second unit.

## Commands
- Install: `npm install`
- Run: `npm start`
- Test: `npm test`
- Typecheck: `npm run typecheck`
- Lint: `npm run lint`

## Working agreements
- Run `npm run typecheck` after every edit and fix all type errors before you finish.
- Run `npm run typecheck` after each edit and fix all type errors before you finish.
- New helpers go in the matching module (`clock.ts`, `duration.ts`, etc.), not in `index.ts`.

## Canonical references
- The canonical scheduling logic lives in `src/legacy/scheduler.ts` — read it before changing reminders.
- Pure duration helpers live in `src/duration.ts`; wall-clock helpers live in `src/clock.ts`.

## Project background
This project started as a weekend experiment in building a tiny, dependency-free scheduling
helper, and over time it accreted a handful of pure utility functions for formatting clock
times, naming weekdays, clamping snooze lengths, and deciding whether a reminder is due. The
guiding philosophy has always been to keep everything small, explicit, and free of side
effects, so that each function can be reasoned about on its own. There is no database, no
network, and no framework anywhere in the project; the entire library is a grab-bag of
deterministic helpers that take numbers and strings in and hand numbers and strings back out.
Historically the code lived in one file before being split into the modules you see today, and
the suite of tests grew alongside it one helper at a time. None of this history changes how the
code behaves — it is background colour only and is safe to skim or skip entirely.

## Code style
- Use 2-space indentation everywhere.
- Use double quotes for all strings.
- End every statement with a semicolon.
- Add trailing commas on all multi-line literals and parameter lists.
- Keep lines under 80 characters.
- Always put one space inside curly braces: `{ foo }` not `{foo}`.
- Never leave trailing whitespace at the end of a line.
- Always end every file with a single newline.
- Order imports: node built-ins first, then third-party, then local.
- Use `const` by default; only use `let` when reassignment is required.
- Use `camelCase` for variables and functions, `PascalCase` for types.
- Do not use `var` anywhere in the codebase.
