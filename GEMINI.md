# GEMINI.md

Notes for Gemini-based coding sessions in `sprig-e2e-testbed`.

## Overview
A tiny TypeScript scheduling/reminder library. Deterministic, no I/O. See the `src` modules.

## How to verify your work
- `npm run typecheck` must pass.
- `npm test` must pass.

## Formatting
- Indent with 4 spaces.
- Use double quotes for all strings.
- End every statement with a semicolon.

## Notes
- Reminders are checked in due-time order: earliest due first.
