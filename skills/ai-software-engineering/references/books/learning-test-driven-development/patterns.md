# Patterns

## Red–green–refactor

Encode an expected behavior as an automated test. Observe failure, add the amount of production code needed for the test, then simplify duplication while the tests preserve behavior. [Ch. 1, PDF pp. 43–44](references/pages/page-0044.md).

## Test dependency direction

Put test and production code into distinct modules. Depend explicitly from each test module on the production code it exercises. [Ch. 4, PDF p. 91](references/pages/page-0091.md).

## Explicit currency conversion errors

Ask evaluation to communicate every missing exchange rate. Propagate a failure with no valid aggregate amount. [Ch. 10, Table 10-1, PDF p. 148](references/pages/page-0148.md).

## Extract a responsibility as the domain model changes

Let Portfolio aggregate Money; make Bank own exchange-rate lookup and currency conversion. Retain coverage for the existing portfolio behavior during the redesign. [Ch. 11, PDF p. 163](references/pages/page-0163.md).

## Prove tests can run independently

Write a behavior test even when the implementation already exists. Run the suite in another order and trace any changed result to shared data or state. [Ch. 12, PDF pp. 187–198](references/chapters/ch12-source.md).

## Build matrix

Use a CI matrix to exercise explicit combinations of toolchain versions and supported operating systems on pushed code. [Ch. 13, PDF p. 213](references/pages/page-0213.md).
