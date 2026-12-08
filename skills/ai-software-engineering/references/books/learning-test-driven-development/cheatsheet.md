# Decision guide

| Situation | Decision in the book | Source |
|---|---|---|
| You have a new externally observable behavior | Write a failing test first; make the smallest change that satisfies it; refactor once green. | [Ch. 1, PDF p. 44](references/pages/page-0044.md) |
| Test and product code share an implicit coupling | Split the modules and keep the dependency from tests to product code. | [Ch. 4, PDF p. 91](references/pages/page-0091.md) |
| A portfolio cannot be evaluated under every required rate | Report the full set of missing rates and withhold a valid Money result on error. | [Ch. 10, PDF p. 148](references/pages/page-0148.md) |
| The aggregate carries unrelated exchange-rate state | Put rate ownership and conversion into Bank. Exercise the domain behavior through tests while redesigning. | [Ch. 11, PDF p. 163](references/pages/page-0163.md) |
| A suite only passes in one order | Treat order changes as evidence of a shared-state dependency; make tests independently establish their prerequisites. | [Ch. 12, PDF p. 187](references/pages/page-0187.md) |
| Runtime or OS variations can break the behavior | Declare a matrix dimension for the variations you support and validate each combination in CI. | [Ch. 13, PDF p. 213](references/pages/page-0213.md) |
