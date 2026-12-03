# Memory

Two things outlive a session under `.specs/`: decisions that constrain future features, and lessons distilled from real verification failures. Where a feature stopped is in its `checks.md` `## Handoff` and in git.

## `.specs/STATE.md`

```markdown
# Project state

## Decisions

| ID | Decision | Rationale | Status | Date |
| --- | --- | --- | --- | --- |
| AD-001 | Webhook ingest is idempotent on provider delivery id | replays are routine and cheap to dedup at the edge | active | 2026-02-14 |
| AD-007 | Money is stored as numeric(12,2) | user, 2026-05-10: "cents broke the tax report" | active | 2026-05-10 |

## Superseded

| ID | Decision | Rationale | Status | Date |
| --- | --- | --- | --- | --- |
| AD-002 | Money is stored in integer cents | one integer type for every amount | superseded by AD-007 | 2026-03-02 |
```

Edit only the bodies of `## Decisions` and `## Superseded`; overwriting the file loses the log. Where the repo already keeps ADRs or a decision log, append there instead and do not start a second one; when its `AGENTS.md` names the log and its entry format, use exactly that one.

A decision belongs here when a future feature has to conform to it: a convention, a pattern, a constraint. Before writing one, answer: does work on **another** screen or **another** feature have to obey this? Yes: it can be an `AD-NNN`, when the three conditions below also hold. No: it stays in the feature's plan. "Calories follow rule X" changes every screen that computes calories, so it is a decision; "the diet table row is 32 px" holds for that screen only, so it stays in the plan. Write it when the choice is made. An answer that departs from a binding source is one too: the Decision says what the product shows instead, the Rationale quotes the question and the option chosen, and the plan's `## Differences from the source` rows cite the id. A `Landing` door that reaches past the feature gets a row in each place: the shape in `Landing`, the constraint here.

**Record sparingly - the log stays useful only by staying small.** Even a project-level decision earns an `AD-NNN` entry only when all three hold:

1. **Hard to reverse** - changing course later carries real cost.
2. **Surprising without context** - a future reader will look at the result and wonder "why did they do it this way?"
3. **The product of a real trade-off** - there were genuine alternatives and you chose one for specific reasons.

If any one is missing, skip it: an easily-reversed choice you will just reverse; an unsurprising one nobody questions; a no-alternative choice records nothing beyond "we did the obvious thing." What typically qualifies: architectural shape, integration patterns between areas, technology choices that carry lock-in, boundary and ownership decisions, and deliberate deviations from the obvious path. A choice that clears all three but is only feature-local still stays in the feature's plan, or in the Tech Decisions table of its `design.md`.

Every `active` `AD-NNN` constrains the work. Conform, or append an entry that supersedes it (set the old row's status to `superseded by AD-NNN`) and say why. An accepted entry is never rewritten: a changed decision is a new entry with the date and the words of who decided. When an entry is superseded in full, move it under a `## Superseded` heading at the end of the file, so the top of the file holds only what applies today; an entry superseded in part stays and its status names the part.

## Resuming work - a new session, or after a compaction

A compaction is a resume: the summary keeps the task and drops the rules. Re-read `core.md` and the reference for the phase the files show, then read `.specs/STATE.md` and the feature's files - `plan.md` and its `**Approved**:` line (or that authorization in checks.md when there is no plan), `checks.md` with its completion marks and `## Handoff`, `proofs.md`, `verification.md` - and reconcile them against git: the commits are fact; a note written before a crash is intent. After a compaction in the middle of a run, continue when the files and git agree, and stop only on a conflict. In a new session, propose the next step before writing code.

Where the files put you - the first row that holds:

| The files show | Next |
| --- | --- |
| plan.md exists without actual `**Approved**:` authorization, or checks.md exists without a plan and without that authorization | present the plan or checks and stop; record authorization already given without asking twice |
| no `checks.md` | Checks |
| a check not closed | Build; a check whose commit is on the branch is closed - mark it |
| a screen and no `**Walked:**` line | the walk and the pictures (build.md) |
| no `proofs.md`, or one at another commit than `HEAD`, and nothing dispatched | `check_proofs.py` |
| `**Dispatched:**` names a sub-agent with no returned report for its dispatched code `HEAD` (`verification.md`); an older report does not count | wait for it; send it again only when it cannot return - a new session - and say so on the line |
| verification.md names an older code `HEAD` | proofs, then a fresh Verifier; preserve its `**Fixes**` count (0-3); evidence-only commits do not stale the review |
| an open finding | fix within scope if fewer than 3 code fixes; increment `**Fixes**`, rerun proofs and a fresh Verifier (with its photos) after a code fix; at the limit go to the user |

## Lessons

You supply the judgement - read the failure, phrase the lesson, cite its grounding - and `scripts/lessons.py` does the bookkeeping: IDs, recurrence across distinct features, candidate→confirmed promotion, pruning, demotion, rendering.

| File | Owner |
| --- | --- |
| `.specs/lessons.json` | the script - do not hand-edit |
| `.specs/LESSONS.md` | the script - read it, do not write it |

`confirmed` lessons are the playbook. `candidate` ones need a second distinct feature. `quarantined` ones failed when applied and are ignored.

### Write - immediately after the report is written

For each finding in `verification.md`, record one lesson:

| Finding | `--signal` |
| --- | --- |
| A check whose test passes without holding its criterion - a `no` in `## Checks`, an assertion looser than the value, a rule proven on too few cases | `weak_test` |
| A criterion that fixed no precise outcome, so no test could hold it | `spec_precision_gap` |
| An example of the Verifier's own that broke a rule | `ac_gap` |
| A check or criterion that contradicts a binding capture | `spec_deviation` |

```bash
python3 <spec-plan>/scripts/lessons.py add \
  --feature "<feature folder>" \
  --signal  "weak_test" \
  --source  "<file:line or check id from the finding>" \
  --text    "<one general, actionable sentence>" \
  --scope   "<optional: billing, routes, repo-layer>"
```

`--source` is required; a lesson with no grounding is an opinion. Deduplication is exact after normalization, so write the general rule in canonical, terse words: "Assert the exact persisted status value, not just that a status field exists", not "the test on line 88 was too weak". One lesson per finding. Lessons about this codebase only, never about how to run the skill. If the report had findings and you recorded nothing, say so in chat.

### Read - at Plan and before writing checks

```bash
python3 <spec-plan>/scripts/lessons.py --root <project> list --status confirmed
python3 <spec-plan>/scripts/lessons.py --root <project> list --status confirmed --scope billing
python3 <spec-plan>/scripts/lessons.py --root <project> list --status confirmed --query idempotency
```

Load `confirmed` only, filtered to the area this feature touches.

### Demotion and turning it off

A confirmed lesson loaded for this feature whose failure recurred anyway: `lessons.py penalize --id L-NNN`. Two penalties quarantine it. To disable the layer for a project, delete `.specs/lessons.json` and `.specs/LESSONS.md`.
