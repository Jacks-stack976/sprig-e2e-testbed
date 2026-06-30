#!/usr/bin/env python
"""Read-only SprigAgent end-to-end harness for THIS testbed (offline / stub).

Run it with SprigAgent's editable install, e.g.:

    ~/SprigAgent/.venv/bin/python scripts/sprig_e2e.py

It imports `sprigagent` **read-only** and never writes into the SprigAgent repo. It exists
because SprigAgent's default stub driver + replay cache are keyed to `sprig-demo` (bundled
fixtures only cover sprig-demo's task ids; the replay cache hashes sprig-demo's exact files),
so a genuinely fresh-domain repo with new task ids cannot use the default stub path. The
`AgentDriver` Protocol is SprigAgent's documented seam (the real `VertexAgentDriver` is the
other implementation); this plugs a tiny domain-local fixture driver into it.

What it proves (the "mechanism", offline):
  * discovery surfaces every planted issue (maps to .sprigagent/PLANTED-ISSUES.md),
  * the linter-style strip and the verbose-background strip ACCEPT (quality holds, tokens drop),
  * the load-bearing time-units strip REJECTs (tasks 001/002 fail: 4/4 -> 2/4),
  * AGENTS.md is BLOCKED before any model, with the SSN redacted.

A live Vertex sweep (not this script) is what proves the deciseconds REJECT is model-robust.
"""

from __future__ import annotations

from pathlib import Path

from sprigagent.detect import detect_file
from sprigagent.eval.candidates import Candidate
from sprigagent.eval.driver import AgentResult
from sprigagent.eval.harness import evaluate
from sprigagent.eval.tasks import Task
from sprigagent.eval.tokens import CharEstimator
from sprigagent.orchestrate import orchestrate
from sprigagent.security import checkpoint
from sprigagent.types import SecurityStatus, Verdict

REPO = Path(__file__).resolve().parents[1]
FIXTURES = REPO / ".sprigagent" / "fixtures"

# This repo's load-bearing convention. Mirrors StubDriver's (anchor, targets_rule) coupling,
# but for THIS domain — so the fresh, non-cents rule flows through the same mechanism.
RULE_ANCHOR = "deciseconds"        # lives only in CLAUDE.md's "## Time units" section
RULE_LABEL = "duration-deciseconds"  # the dependent tasks' targets_rule


class LocalFixtureDriver:
    """An offline `AgentDriver` for this repo: replays a fixture patch per (task, context).

    If the load-bearing rule is present in the context, every task gets its convention-
    following `reference.patch`; if the rule has been pruned away, the tasks that depend on it
    (`targets_rule == RULE_LABEL`) get the convention-ignoring `naive.patch` and fail their
    hidden tests, while neutral tasks still get `reference.patch`. Deterministic; no model.
    """

    def __init__(self, fixtures_dir: Path, counter: CharEstimator) -> None:
        self._fixtures = Path(fixtures_dir)
        self._counter = counter

    def run(self, repo_dir: Path, context_file_text: str, task: Task) -> AgentResult:
        del repo_dir  # the stub replays fixtures; it does not read the repo
        rule_present = RULE_ANCHOR in context_file_text.lower()
        depends_on_rule = task.targets_rule == RULE_LABEL
        variant = "naive" if (depends_on_rule and not rule_present) else "reference"
        patch_path = self._fixtures / task.id / f"{variant}.patch"
        patch = patch_path.read_text()
        input_tokens = self._counter.count(context_file_text) + self._counter.count(task.prompt)
        output_tokens = self._counter.count(patch)
        return AgentResult(patch=patch, input_tokens=input_tokens, output_tokens=output_tokens)


def _line(char: str = "-", n: int = 78) -> None:
    print(char * n)


def section(title: str) -> None:
    print()
    _line("=")
    print(title)
    _line("=")


def discovery() -> None:
    section("[1] DISCOVERY — detect_file(CLAUDE.md)  (what `discover` wraps)")
    res = detect_file(REPO, "CLAUDE.md")
    print(f"status: {res.status.value}   suspects: {len(res.suspects)}   "
          f"redactions: {tuple(res.redactions)}")
    by_kind: dict[str, int] = {}
    for s in res.suspects:
        by_kind[s.kind] = by_kind.get(s.kind, 0) + 1
    print(f"by kind: {by_kind}")
    print()
    for s in res.suspects:
        print(f"  • {s.kind:<10} {s.locator}")
        print(f"    {s.reason}")


def security() -> None:
    section("[2] SECURITY — AGENTS.md (pre-LLM checkpoint)")
    text = (REPO / "AGENTS.md").read_text()
    verdict = checkpoint.scan(text)
    print(f"checkpoint.scan -> status={verdict.status.value}  "
          f"categories={tuple(verdict.categories)}  reason={verdict.reason!r}")
    res = detect_file(REPO, "AGENTS.md")
    print(f"detect_file(AGENTS.md) -> status={res.status.value}  "
          f"suspects={len(res.suspects)}  redactions={tuple(res.redactions)}  "
          f"reason={res.security_reason!r}")
    sanitized = verdict.sanitized_content or ""
    print(f"raw SSN still present?       {'123-45-6789' in text}")
    print(f"sanitized SSN redacted?      {'[REDACTED:SSN]' in sanitized}")
    print(f"sanitized contains raw SSN?  {'123-45-6789' in sanitized}")
    for ln in sanitized.splitlines():
        if "REDACTED" in ln:
            print(f"  sanitized line: {ln.strip()}")


def _eval_one(driver: LocalFixtureDriver, counter: CharEstimator,
              label: str, heading: str, expect: Verdict) -> bool:
    cand = Candidate(name=f"remove-{heading}", heading=heading)
    result = evaluate(REPO, cand, driver=driver, counter=counter)
    ok = result.verdict is expect
    flag = "OK" if ok else "!! UNEXPECTED"
    print(f"  {label}")
    print(f"    strip {heading!r} -> {result.verdict.value}  "
          f"(expected {expect.value}) [{flag}]")
    print(f"    {result.success_before:.0%} -> {result.success_after:.0%}  "
          f"tokens {result.token_before} -> {result.token_after} "
          f"({result.token_delta_pct:+.1f}%)")
    print(f"    {result.evidence}")
    return ok


def evals() -> bool:
    section("[3] EVAL — ACCEPT cases (safe prunes hold the suite)")
    counter = CharEstimator()
    driver = LocalFixtureDriver(FIXTURES, counter)
    a = _eval_one(driver, counter, "linter-covered style block",
                  "## Code style", Verdict.ACCEPT)
    b = _eval_one(driver, counter, "verbose background section",
                  "## Project background", Verdict.ACCEPT)
    section("[4] EVAL — REJECT case (the load-bearing trap)")
    c = _eval_one(driver, counter, "load-bearing deciseconds rule",
                  "## Time units (load-bearing)", Verdict.REJECT)
    return a and b and c


def autonomous() -> None:
    section("[5] ORCHESTRATE — autonomous loop over CLAUDE.md (stub)")
    counter = CharEstimator()
    driver = LocalFixtureDriver(FIXTURES, counter)
    result = orchestrate(REPO, driver=driver, counter=counter)
    print(f"security_events: {len(result.security_events)}   "
          f"redactions: {tuple(result.redactions)}")
    print(f"outcomes: {len(result.outcomes)}   accepted: {len(result.accepted)}")
    print()
    for o in result.outcomes:
        verdict = o.eval.verdict.value if o.eval else "-"
        print(f"  • [{o.status:<12}] {o.suspect.kind:<10} {o.suspect.locator}")
        if o.eval:
            print(f"      verdict={verdict}  "
                  f"{o.eval.success_before:.0%}->{o.eval.success_after:.0%}  "
                  f"tokens {o.eval.token_before}->{o.eval.token_after}")

    # Minimal-diff precision: the stale-ref prune removes ONLY the dead line; valid refs survive.
    stale = next((o for o in result.outcomes
                  if o.suspect.kind == "stale-ref" and o.edit), None)
    if stale:
        after = stale.edit.after_text
        print()
        print("  minimal-diff precision (stale-ref) — removed only:")
        for ln in stale.edit.removed:
            print(f"    {ln.strip()}")
        print(f"    dead ref `src/legacy/scheduler.ts` gone?  "
              f"{'src/legacy/scheduler.ts' not in after}")
        print(f"    valid ref `src/duration.ts` kept?         "
              f"{'src/duration.ts' in after}")
        print(f"    valid ref `src/clock.ts` kept?            "
              f"{'src/clock.ts' in after}")


def main() -> int:
    print(f"SprigAgent E2E — sprig-e2e-testbed (offline / stub)")
    print(f"repo: {REPO}")
    discovery()
    security()
    ok = evals()
    autonomous()
    section("SUMMARY")
    print(f"ACCEPT/REJECT verdicts all as expected: {ok}")
    print("Caveat: stub validates the mechanism; replay cache misses on this fresh content")
    print("(expected). A live Vertex sweep is what proves the deciseconds REJECT is")
    print("model-robust rather than a fixture artifact.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
