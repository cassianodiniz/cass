# Decision guide

| Situation | Decision to evaluate | Evidence |
|---|---|---|
| A step has defined preconditions and failures | Encode guard, action and retry exhaustion as state transitions. | [Ch. 1, PDF p. 29](references/pages/page-0029.md) |
| The task needs feedback after an operation | Use an action/observation loop with an explicit stop rule. | [Ch. 2, PDF p. 57](references/pages/page-0057.md) |
| A handoff introduces malformed or disallowed objects | Validate at the boundary and route repair/failure separately from valid state. | [Ch. 5, PDF p. 203](references/pages/page-0203.md) |
| An agent can take consequential actions | Mediate execution via policy, scoped permissions, supervision and audit. | [Ch. 6, PDF p. 224](references/pages/page-0224.md) |
| Valid schemas hide inconsistent classifications | Benchmark semantic outcomes by model and run. | [Ch. 7, PDF p. 289](references/pages/page-0289.md) |
| Customer-facing behavior changes over time | Collect production traces, curate failures and compare candidate outcomes. | [Ch. 9, PDF p. 349](references/pages/page-0349.md) |
| Persistent history grows in cost or preserves bias | Define explicit retention, compression and deletion. | [Ch. 10, PDF p. 402](references/pages/page-0402.md) |
| Planner decisions are often repeated at the same state | Measure reusability at each cache tier and preserve applicable context constraints. | [Ch. 11, PDF pp. 435–453](references/pages/page-0447.md) |
| A trust boundary crosses from model text to tools and memory | Map possible propagation and place separate controls on execution and persistence. | [Ch. 12, PDF p. 461](references/pages/page-0461.md) |
