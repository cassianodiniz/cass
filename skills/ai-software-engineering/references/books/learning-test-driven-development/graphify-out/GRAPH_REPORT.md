# Graph Report - chapters  (2026-12-08)

## Corpus Check
- 15 files · ~58,662 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 296 nodes · 359 edges · 17 communities (13 shown, 4 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 12 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Multicurrency Money
- Evaluating a Portfolio
- Retrospective
- Banking on Redesign
- Modules in JavaScript
- Continuous Integration
- Test Order
- Introduction and Setup
- Portfolio
- Packages and Modules in Go
- Currencies, Currencies, Everywhere
- Separation of Concerns
- Currencies, Currencies, Everywhere 2
- Error Handling
- Retrospective 2
- Retrospective 4

## God Nodes (most connected - your core abstractions)
1. `USD Multiplication` - 8 edges
2. `Money` - 8 edges
3. `Portfolio Evaluation with Missing Exchange Rates` - 8 edges
4. `Introduction and Setup` - 7 edges
5. `Red-Green-Refactor` - 7 edges
6. `Exchange rate hashmap` - 7 edges
7. `Empty exchange-rate table experiment` - 7 edges
8. `GitHub Actions Workflow` - 7 edges
9. `Cyclomatic Complexity` - 7 edges
10. `Whole-Value Assertions` - 6 edges

## Surprising Connections (you probably didn't know these)
- `Red-Green-Refactor` --conceptually_related_to--> `Modified Red–Green–Refactor cycle for silent tests`  [INFERRED]
  ch01-source.md → ch06-source.md
- `No-Op Add` --references--> `Hardcoded Implementation`  [EXTRACTED]
  ch03-source.md → ch01-source.md
- `Redundant Tests` --semantically_similar_to--> `Don't Repeat Yourself`  [INFERRED] [semantically similar]
  ch04-source.md → ch02-source.md
- `Exchange Rates` --conceptually_related_to--> `Exchange rate table (Table 9-1)`  [INFERRED]
  ch03-source.md → ch09-source.md
- `Explicit Module Dependency` --conceptually_related_to--> `One-way dependency from JavaScript tests to production`  [INFERRED]
  ch04-source.md → ch06-source.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Bank, Portfolio, and Money Design** — references_chapters_ch11_source_bank, references_chapters_ch11_source_portfolio, references_chapters_ch11_source_money, references_chapters_ch11_source_method_injection [EXTRACTED 1.00]
- **Chapter 13 CI and Delivery Continuum** — references_chapters_ch13_source_continuous_integration, references_chapters_ch13_source_continuous_deployment, references_chapters_ch13_source_continuous_delivery [EXTRACTED 1.00]
- **Numerical Cases Missing from the Money Checklist** — references_chapters_ch14_source_completeness, references_chapters_ch14_source_overflow, references_chapters_ch14_source_underflow, references_chapters_ch14_source_division_by_zero [EXTRACTED 1.00]
- **Cross-language mixed-currency portfolio evaluation** — references_chapters_ch08_source_directional_currency_conversion, references_chapters_ch08_source_eur_to_usd_exchange_rate_of_1_2, references_chapters_ch08_source_identity_conversion_for_the_same_currency, references_chapters_ch08_source_convert_before_totaling_a_portfolio [EXTRACTED 1.00]
- **Component Instability from Incoming and Outgoing Dependencies** — references_chapters_ch14_source_component_instability, references_chapters_ch14_source_afferent_coupling, references_chapters_ch14_source_efferent_coupling [EXTRACTED 1.00]
- **Per-Test Bank Fixture Across Languages** — references_chapters_ch12_source_go_per_test_fixture_initialization, references_chapters_ch12_source_javascript_test_harness_setup, references_chapters_ch12_source_python_unittest_fixture_isolation, references_chapters_ch12_source_test_independence [EXTRACTED 1.00]
- **JavaScript test discovery and execution** — references_chapters_ch06_source_moneytest_runalltests, references_chapters_ch06_source_moneytest_getalltestmethods, references_chapters_ch06_source_reflect_get, references_chapters_ch06_source_reflect_apply, references_chapters_ch06_source_continuing_after_a_failed_assertion [EXTRACTED 1.00]
- **Missing exchange rate outcomes across implementations** — references_chapters_ch09_source_empty_exchange_rate_table_experiment, references_chapters_ch09_source_go_zero_value_for_a_missing_map_key, references_chapters_ch09_source_javascript_undefined_for_a_missing_map_key, references_chapters_ch09_source_python_keyerror_for_a_missing_dictionary_key, references_chapters_ch09_source_error_handling_for_unspecified_exchange_rates [EXTRACTED 1.00]
- **Ordered phases of Red-Green-Refactor** — references_chapters_ch01_source_red_phase, references_chapters_ch01_source_green_phase, references_chapters_ch01_source_refactor_phase [EXTRACTED 1.00]
- **Review by coverage, edge cases and living documentation** — references_chapters_ch04_source_redundant_tests, references_chapters_ch04_source_line_coverage, references_chapters_ch04_source_significant_edge_case, references_chapters_ch04_source_living_documentation [EXTRACTED 1.00]
- **Three Dimensions of the Code Retrospective** — references_chapters_ch14_source_code_profile, references_chapters_ch14_source_code_purpose, references_chapters_ch14_source_development_process [EXTRACTED 1.00]
- **Same-currency test drives aggregate, addition and valuation** — references_chapters_ch03_source_same_currency_addition, references_chapters_ch02_source_money, references_chapters_ch03_source_portfolio, references_chapters_ch03_source_portfolio_add, references_chapters_ch03_source_portfolio_evaluate [EXTRACTED 1.00]

## Communities (17 total, 4 thin omitted)

### Community 0 - "Multicurrency Money"
Cohesion: 0.07
Nodes (8): Node.js, Node.js assert, Go testing.T, Python unittest, The Money Problem, assert.deepStrictEqual, Money.__eq__, Multicurrency Money

### Community 1 - "Evaluating a Portfolio"
Cohesion: 0.07
Nodes (24): JavaScript Money, JavaScript Portfolio, JavaScript Portfolio.evaluate, Node assert package, ReferenceError after extracting modules, test_money.js, functools.reduce, Modules in Python (+16 more)

### Community 2 - "Retrospective"
Cohesion: 0.07
Nodes (6): Agile Retrospectives: Making Good Teams Great, Arthur Watson, go vet, gocyclo, Retrospective, Thomas McCabe

### Community 4 - "Modules in JavaScript"
Cohesion: 0.10
Nodes (13): assert.AssertionError, Dojo Toolkit, JavaScript: The Good Parts, Modules in JavaScript, MoneyTest, MoneyTest.getAllTestMethods, MoneyTest.runAllTests, MoneyTest.testMultiplication (+5 more)

### Community 5 - "Continuous Integration"
Cohesion: 0.12
Nodes (6): Continuous Delivery by Jez Humble and David Farley, Docker, Git, Object-Oriented Analysis and Design with Applications, Principles behind the Agile Manifesto, YAML

### Community 6 - "Test Order"
Cohesion: 0.12
Nodes (5): Banking on Redesign, Patterns of Enterprise Application Architecture, Go Test -shuffle Flag, pytest-random-order, Test Order

### Community 7 - "Introduction and Setup"
Cohesion: 0.16
Nodes (8): Clean Code: A Learning, Git, GitHub, Go, Introduction and Setup, Python 3, TDD_PROJECT_ROOT Environment Variable, CI/CD Pipeline

### Community 8 - "Portfolio"
Cohesion: 0.16
Nodes (3): Chapter 3: Portfolio, JavaScript Array.reduce, Python functools.reduce

### Community 9 - "Packages and Modules in Go"
Cohesion: 0.16
Nodes (10): Go main package, Go Portfolio, Go testing package, Money struct, money_test.go, NewMoney, Packages and Modules in Go, tdd Go module (+2 more)

### Community 10 - "Currencies, Currencies, Everywhere"
Cohesion: 0.22
Nodes (6): Currencies, Currencies, Everywhere, Go exchangeRates map[string]float64, JavaScript exchangeRates Map, Python exchangeRates dictionary, Python KeyError for a missing dictionary key, The Mythical Man-Month

### Community 12 - "Currencies, Currencies, Everywhere 2"
Cohesion: 0.20
Nodes (5): Evaluating a Portfolio, Exchange rate table (Table 9-1), Go TestAdditionOfDollarsAndWons, JavaScript testAdditionOfDollarsAndWons, Python testAdditionOfDollarsAndWons

### Community 13 - "Error Handling"
Cohesion: 0.29
Nodes (3): Kent Beck, Martin Fowler CodeSmell, Test-Driven Development by Example

### Community 14 - "Retrospective 2"
Cohesion: 0.29
Nodes (4): Ham Vocke, Kent Beck, Mike Cohn, Test Pyramid

## Knowledge Gaps
- **54 isolated node(s):** `Clean Code: A Learning`, `Python 3`, `Go testing.T`, `Python unittest`, `assert.deepStrictEqual` (+49 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 107 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Exchange rate table (Table 9-1)` connect `Currencies, Currencies, Everywhere 2` to `Portfolio`, `Evaluating a Portfolio`, `Currencies, Currencies, Everywhere`?**
  _High betweenness centrality (0.238) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Portfolio Evaluation with Missing Exchange Rates` (e.g. with `Error handling for unspecified exchange rates` and `Portfolio Aggregation of Missing Rate Errors`) actually correct?**
  _`Portfolio Evaluation with Missing Exchange Rates` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Clean Code: A Learning`, `Python 3`, `Go testing.T` to the rest of the system?**
  _54 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Multicurrency Money` be split into smaller, more focused modules?**
  _Cohesion score 0.06538461538461539 - nodes in this community are weakly interconnected._
- **Why does `Exchange Rates` connect `Portfolio` to `Currencies, Currencies, Everywhere 2`?**
  _High betweenness centrality (0.214) - this node is a cross-community bridge._
- **Should `Evaluating a Portfolio` be split into smaller, more focused modules?**
  _Cohesion score 0.07308377896613191 - nodes in this community are weakly interconnected._
- **Should `Retrospective` be split into smaller, more focused modules?**
  _Cohesion score 0.0677361853832442 - nodes in this community are weakly interconnected._

Semantic token usage is unavailable from the host subagent API. The zero-valued counters above do not mean zero model usage.


## Source coverage

- ch00-source.md: 344 of 344 lines reviewed.
- ch01-source.md: 943 of 943 lines reviewed.
- ch02-source.md: 761 of 761 lines reviewed.
- ch03-source.md: 510 of 510 lines reviewed.
- ch04-source.md: 185 of 185 lines reviewed.
- ch05-source.md: 385 of 385 lines reviewed.
- ch06-source.md: 806 of 806 lines reviewed.
- ch07-source.md: 159 of 159 lines reviewed.
- ch08-source.md: 503 of 503 lines reviewed.
- ch09-source.md: 463 of 463 lines reviewed.
- ch10-source.md: 670 of 670 lines reviewed.
- ch11-source.md: 1199 of 1199 lines reviewed.
- ch12-source.md: 504 of 504 lines reviewed.
- ch13-source.md: 941 of 941 lines reviewed.
- ch14-source.md: 899 of 899 lines reviewed.
