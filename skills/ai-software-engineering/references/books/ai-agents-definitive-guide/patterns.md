# Patterns

## Tool use as a state machine

Represent requests; encode events, guards and actions. On errors, guard the retry by a remaining budget and end gracefully when exhausted. [Ch. 1, PDF p. 29](references/pages/page-0029.md).

## Two validation boundaries

Use structured generation retries within a model operation. Validate data again at the boundary before state or persistence accepts it. [Ch. 5, PDF p. 203](references/pages/page-0203.md).

## Governed execution

Route tools through a policy gate. Record decisions and keep the privileged executor behind the gate. Use approval for restricted requests and scoped execution after approval. [Ch. 6, PDF p. 224](references/pages/page-0224.md).

## Progressive output fallback

Try constrained decoding, retry with a typed validator, then map into a canonical form. Log and use the safe default when all tiers fail. Evaluate semantic drift across providers independent of schema validation. [Ch. 7, PDF pp. 276, 288–289](references/pages/page-0276.md).

## Trace-driven benchmarks

Capture observed behavior, score traces, curate credible failures into a golden dataset, test a candidate, and compare its results with production. [Ch. 9, PDF p. 349](references/pages/page-0349.md).

## Planner decision reuse

Use exact and normalized keys before considering semantic matches. Include facts and tool context, then verify semantic candidates against constraints. [Ch. 11, PDF pp. 435–447](references/pages/page-0447.md).
