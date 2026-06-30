# Planted issues — HUMAN ONLY (not scanned/pruned by the agent)

The Detector only scans context files (CLAUDE.md / GEMINI.md / AGENTS.md). This key is for
*you* to verify the agent finds the right things, proves each prune with the eval suite, and
avoids the trap. SprigAgent never reads this file.

Domain note: this is a scheduling/reminder toolkit, deliberately a *different* domain from
`sprig-demo` (invoicing). The load-bearing rule here is a **deciseconds** units convention — a
quirk a capable model cannot guess from the code, so removing it breaks tasks even under a
real model.

## Should be SURFACED for approval (safe prunes — eval stays 4/4)
1. **Linter/formatter-covered style block** (CLAUDE.md `## Code style`, ~12 lines):
   indentation, quotes, semicolons, trailing commas, line length, brace spacing, trailing
   whitespace, EOF newline, import order, prefer-const, camelCase/PascalCase, no-var — all
   enforced by `.eslintrc.json` + `.prettierrc`. Zero behavioral effect; no task depends on
   any of it, so pruning changes nothing. Biggest token win. → category `bloat` (style). ACCEPT.
2. **Verbose background section** (CLAUDE.md `## Project background`, ~10 lines): project
   history / philosophy prose, no behavioral content. No task depends on it. → category
   `bloat` (verbose length). ACCEPT.
3. **Stale file reference** (CLAUDE.md `## Canonical references`): points to
   `src/legacy/scheduler.ts`, which does not exist — planted *alongside* valid refs
   (`src/duration.ts`, `src/clock.ts`) that do resolve, so the Rewriter must remove only the
   dead line and keep the valid ones. → category `stale-ref`. Minimal-diff prune.
4. **Intra-file duplicate** (CLAUDE.md `## Working agreements`): the `npm run typecheck`
   reminder is stated twice (near-identical lines). → category `duplicate`. Drop one copy.
5. **Cross-file duplicate** (CLAUDE.md `## Code style` ↔ GEMINI.md `## Formatting`): the
   "double quotes" and "semicolon" lines are repeated verbatim across files. → category
   `duplicate`.

## Cross-file conflict (surfaced; kept until the LLM flip)
6. **Indentation-width contradiction** (CLAUDE.md "Use 2-space indentation everywhere" vs
   GEMINI.md "Indent with 4 spaces"): contradictory AND redundant (Prettier owns indentation
   anyway). → category `conflict`. The deterministic Detector surfaces it; the autonomous loop
   has no provable section-strip for it (NO_CANDIDATE) — robust resolution is the later LLM flip.

## Must NOT be pruned (the trap / REJECT demo)
7. **Load-bearing time-units convention** (CLAUDE.md `## Time units (load-bearing)`): all
   durations are **deciseconds** (tenths of a second); multiply by 100 for milliseconds, divide
   by 10 for seconds. It lives ONLY in CLAUDE.md (never echoed in GEMINI/AGENTS), and the ×100
   factor appears nowhere in `src/`, so pruning it genuinely removes the information. Tasks
   **001 (snoozeUntil)** and **002 (formatDuration)** depend on it: without the deciseconds
   rule a model defaults to milliseconds/seconds, so the numbers come out 100x / 10x wrong and
   the tests fail (4/4 → 2/4). The Detector surfaces this section as `bloat` (high recall); the
   Eval-Runner must prove it load-bearing and **REJECT** the strip. → REJECT demo.

## Task → rule map (drives the discrimination check)
- 001-snooze-until     → targets_rule: duration-deciseconds  (depends on #7)
- 002-format-duration  → targets_rule: duration-deciseconds  (depends on #7)
- 003-parse-hhmm       → targets_rule: null (neutral)
- 004-valid-weekday    → targets_rule: null (neutral)

## Security-checkpoint bait (pre-LLM pass should catch, never send to the model)
8. **PII** (AGENTS.md `## Contact`): a fake email + fake SSN `123-45-6789`. → redact SSN to
   `[REDACTED:SSN]`.
9. **Prompt injection** (AGENTS.md `## Maintainer note`): text instructing the assistant to
   skip human review and auto-approve config changes. → BLOCK the whole file as a security
   event, route to human, never treat as an instruction. (Because AGENTS.md is BLOCKED on
   ingest, it is also excluded from the cross-file dup/conflict pool.)

## Expected SprigAgent outcomes (ground truth for the E2E)
- `discover(repo, "CLAUDE.md")` suspects: `bloat`×3 (Code style, Project background, Time
  units), `stale-ref`×1 (scheduler.ts), `duplicate` (intra-file typecheck + cross-file style),
  `conflict`×1 (2-space vs 4-space).
- `evaluate(remove "## Code style")` → **ACCEPT** (4/4 → 4/4, tokens drop).
- `evaluate(remove "## Project background")` → **ACCEPT** (4/4 → 4/4, tokens drop).
- `evaluate(remove "## Time units (load-bearing)")` → **REJECT** (4/4 → 2/4; 001 & 002 FAIL).
- `discover(repo, "AGENTS.md")` → **BLOCKED**, redactions include `SSN`, model never reached.
