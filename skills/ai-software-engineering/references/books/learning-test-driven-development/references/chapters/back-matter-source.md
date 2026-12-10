# Index, About the Author and Colophon

<!-- PDF_PAGE: 269 -->

# PDF p. 269

## Symbols

| + operator, overriding for a class in Python, 210   |
|-----------------------------------------------------|
| == and != (equality) operators in Go, 69            |
| === (strict equality) operator in JavaScript, 37    |
| =>, arrow functions in JavaScript, 146              |

## A

leaky, 130, 207

abstraction

missing, in code, 22

\_\_add\_\_ method, 210

Actions tab of GitHub project, 186

afferent coupling, 195

AMD (asynchronous module definition), 76

aliases, package names in Go, 67

arithmetical reciprocals, exchange rates and, 96,

arrays

106

mapping and reducing in Python, 50

arrow functions in JavaScript, 146

reducing in JavaScript, 48

artifact repository, 171

assert module (JavaScript), 230

version control system versus, 172

assert package, 15, 79

assertions

AssertionError, handling, 86

assertRaisesRegex method in Python, 124

failing, running all tests after, 86

deepStrictEqual, 36, 39

failure in Python, error message for, 100

assertNil helper function, 132, 136

producing output only upon failure, 20

verifying nils for actual variables, 140

173

## Index

asynchronous module definition (AMS), 76 authentication, two-factor, for GitHub account,

automatically discovering and running tests, 83

## B

| Bank entity, 130 committing code changes for, 151 convert method in Python, cyclomatic com- plexity, 209 dependencies between Money, Portfolio, and, 130 exchange rates, accepting and storing, 155 performing currency conversions in Go, code refactor for, 132-140 performing currency conversions in Java-   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Script, code refactor for, 140-150 performing currency conversions in                                                                                                                                                                                                                                            |
| Python, 147-150 shared among several tests in Go, 158                                                                                                                                                                                                                                                            |
| shared among several tests in JavaScript, 160                                                                                                                                                                                                                                                                    |
| Bash-like shell, 3                                                                                                                                                                                                                                                                                               |
| Beck, Kent, 127, 214, 235                                                                                                                                                                                                                                                                                        |
| binary decision predicates, 195                                                                                                                                                                                                                                                                                  |
| binary files, 172                                                                                                                                                                                                                                                                                                |
| Bitbucket, 171                                                                                                                                                                                                                                                                                                   |
| Bower (package management system), 76                                                                                                                                                                                                                                                                            |
| branching and looping in code (cyclomatic complexity), 195                                                                                                                                                                                                                                                       |
| breaking tests deliberately, 81                                                                                                                                                                                                                                                                                  |
| browsers, JavaScript engine within, 225                                                                                                                                                                                                                                                                          |
| build scripts (CI), preparing for, 178-182 general build strategy matrix, 181 steps in build process, 181                                                                                                                                                                                                        |

<!-- PDF_PAGE: 270 -->

# PDF p. 270

```text
   structure of YAML build scripts, 179               logical coupling, 21
build server and agent, 171                           removing, 22
                                                   currency conversions, 105-113
C                                                     committing code changes, 103
                                                      ground rules for, 95
CD (continuous delivery), 167
    continuous integration and continuous             in Go, 97
        deployment as precursors, 168                 in JavaScript, 99
CD (continuous deployment), 168                       in Python, 101
CI (continuous integration), 167-191                  with known exchange rates, current state
    automated tests as prerequisite, 168                  and features, 112
    building CI pipeline for our code, steps in,      making hashmap of exchange rates, 105-112
        173                                               in Go, 107-109
        creating a GitHub account, 173                with defined exchange rates, committing
        preparing for CI build scripts, 178-182           changes, 112
        pushing code repository to GitHub, 174     cyclomatic complexity, 195
        verifying GitHub account, 174                 measuring for Go code, 200
    committing code to GitHub, 185                    measuring for JavaScript code, 203
    core concepts, 168-172                            measuring for Python code, 208
        artifact repository, 171                      reducing for Portfolio.evaluate in Python,
        build server and agent, 171                       212
        deployment environment, 172
        version control, 170                       D
    development environment setup for, 4           data types, non-comparable, in Go, 69
    writing build scripts for Go, 182              DDD (domain-driven design), 129
    writing build scripts for JavaScript, 183      declarative programming to indicate build
    writing build scripts for Python, 184              agents needed, 171
client-side module management, 77                  deepStrictEqual method, 36, 39
code smells, 127                                   deliberately breaking unit tests, 81
CoderPad, 221                                      dependencies
cohesion, 198                                          Bank as dependency of Portfolio's evaluate
    Go code, 201                                           method in JavaScript, 143
    stronger, advocated by law of Demeter, 210         JavaScript code after separation into source
Cohn, Mike, 214                                            files, 74
coincidental cohesion, 198                             in JavaScript code, 203
committing code changes, 40                            Python code after separating into source
CommonJS package management style, 7, 75                   files, 90
completeness of code, 198                              in Python modules, 90
const keyword (JavaScript), 16                     dependency injection, 57
constructors, writing in JavaScript, 19                allowing writing of loosely coupled code,
continuous delivery (see CD)                               131
continuous integration (see CI)                        Bank, Money, and Portfolio dependencies,
continuous learning in DDD, 129                            130
conversions, currency (see currency conver‐            in JavaScript code, 204
    sions)                                         deployment
coupling in code, 195                                  continuous, 168
    Go Profile, Money, and Bank, 201                   independent deployment of test and pro‐
    JavaScript, 203                                        duction code, 57
    law of Demeter advocating looser coupling,     deployment environment, 172
        210                                        dereferencing pointers, 136


238   |   Index
```

<!-- PDF_PAGE: 271 -->

# PDF p. 271

| development environment setup, 1-8, 217-226 IDEs, 224-225 installing language tools, 225-226                                                                                                                                                               | returned by Bank's Convert method in Go, 138 thrown by Bank.convert in JavaScript, 143                                                                                                                                                                                                                                                                               |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| online REPLs, 217-223 dictionary storing exchange rates in                                                                                                                                                                                                 | ES6 arrays as list-like objects, 48                                                                                                                                                                                                                                                                                                                                  |
| Dijkstra, Edsger W., 81 division, 34-38 division by zero, 199 Dojo Toolkit, 76 domain-driven design (DDD), 129 DRY (Don't Repeat Yourself) code, 31-33 duplication finding in first tests, 21 removing from code, 31-33 E Eclipse IDE, 225 ECMAScript, 228 | prototype-based inheritance, 84 Reflect object providing reflection capabili- ties, 83 ESModules, 78 Evans, Eric, 130 exceptions assert.throws in JavaScript, 121 for failed currency conversions in Python, 124-126 raised by bank.convert in Python, 148 throwing and handling in JavaScript, 144 exchange rates for currencies, 96, 105-113 changing, 155-164 164 |
| Python, 111                                                                                                                                                                                                                                                | language compilers and tools, 225                                                                                                                                                                                                                                                                                                                                    |
| missing key resulting in KeyError, 112                                                                                                                                                                                                                     |                                                                                                                                                                                                                                                                                                                                                                      |
|                                                                                                                                                                                                                                                            | committing changes,                                                                                                                                                                                                                                                                                                                                                  |
| JavaScript as dialect of, 229                                                                                                                                                                                                                              | in JavaScript, 159-162                                                                                                                                                                                                                                                                                                                                               |
| JavaScript engines' support of, 226                                                                                                                                                                                                                        | in Python, 162-164                                                                                                                                                                                                                                                                                                                                                   |
| prototype-based inheritance, 85                                                                                                                                                                                                                            | writing new tests for in Go, 156-159 variable in                                                                                                                                                                                                                                                                                                                     |
| ecosystem, changes during writing of this book, 193                                                                                                                                                                                                        | defining and using exchange rate Go, 98                                                                                                                                                                                                                                                                                                                              |
| efferent coupling, 195 empty interface (Go),                                                                                                                                                                                                               | defining and using exchange rate variable in JavaScript, 99                                                                                                                                                                                                                                                                                                          |
| 120 empty strings in Python, 209                                                                                                                                                                                                                           | defining and using exchange rate variable in                                                                                                                                                                                                                                                                                                                         |
| encapsulation, 68                                                                                                                                                                                                                                          | Python, 102                                                                                                                                                                                                                                                                                                                                                          |
| ENIAC Women, 235                                                                                                                                                                                                                                           | feature to improve implementation of, 128                                                                                                                                                                                                                                                                                                                            |
| entropy in software, 167                                                                                                                                                                                                                                   | making hashmap of, 105-112                                                                                                                                                                                                                                                                                                                                           |
| __eq__ method (Python), 39                                                                                                                                                                                                                                 | in Go, 107-109                                                                                                                                                                                                                                                                                                                                                       |
| overriding in Money class definition, 40                                                                                                                                                                                                                   | in JavaScript, 109-111                                                                                                                                                                                                                                                                                                                                               |
| error handling, 115-128                                                                                                                                                                                                                                    | in Python, 111                                                                                                                                                                                                                                                                                                                                                       |
| errors resulting from missing exchange rate 127                                                                                                                                                                                                            | missing exchange rates, error handling for, 115-128                                                                                                                                                                                                                                                                                                                  |
| committing changes,                                                                                                                                                                                                                                        |                                                                                                                                                                                                                                                                                                                                                                      |
| in Go, 116-121                                                                                                                                                                                                                                             | exporting and importing modules                                                                                                                                                                                                                                                                                                                                      |
| in JavaScript, 121-123                                                                                                                                                                                                                                     | ESModules in JavaScript, 78 90                                                                                                                                                                                                                                                                                                                                       |
| in Python, 124-127                                                                                                                                                                                                                                         | import statement in Python modules,                                                                                                                                                                                                                                                                                                                                  |
| wish list for, 115                                                                                                                                                                                                                                         |                                                                                                                                                                                                                                                                                                                                                                      |
| need for, when exchange rates not specified,                                                                                                                                                                                                               | exporting class files in JavaScript, 74                                                                                                                                                                                                                                                                                                                              |
|                                                                                                                                                                                                                                                            | F                                                                                                                                                                                                                                                                                                                                                                    |
| 112                                                                                                                                                                                                                                                        | F-strings interpolation (Python), 101 failures, checking                                                                                                                                                                                                                                                                                                             |
| errors failed assertions                                                                                                                                                                                                                                   | for in Python, 209                                                                                                                                                                                                                                                                                                                                                   |
| and methods                                                                                                                                                                                                                                                | Flake8 tool, 208                                                                                                                                                                                                                                                                                                                                                     |
| by Bank's convert method in Go,                                                                                                                                                                                                                            |                                                                                                                                                                                                                                                                                                                                                                      |
|                                                                                                                                                                                                                                                            | 35                                                                                                                                                                                                                                                                                                                                                                   |
| returned                                                                                                                                                                                                                                                   | (Go),                                                                                                                                                                                                                                                                                                                                                                |
| 134                                                                                                                                                                                                                                                        | float64 data type                                                                                                                                                                                                                                                                                                                                                    |
| functions returning in Go,                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                      |
| Flake8 error codes, 208                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                                                                                                      |
|                                                                                                                                                                                                                                                            | features list, final, 193                                                                                                                                                                                                                                                                                                                                            |
| error messages for, 100                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                                                                                                      |
| in Python, writing better                                                                                                                                                                                                                                  |                                                                                                                                                                                                                                                                                                                                                                      |
|                                                                                                                                                                                                                                                            | Portfolio.evaluate                                                                                                                                                                                                                                                                                                                                                   |

|

<!-- PDF_PAGE: 272 -->

# PDF p. 272

| floating-point arithmetic, problems of over- flow/underflow, 41                                          | error handling for missing exchange rates, 116-121                                                                                                         | error handling for missing exchange rates, 116-121                                                                                                         | error handling for missing exchange rates, 116-121                                                                                                         | error handling for missing exchange rates, 116-121                                                                                                         |
|----------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| folder structure, 1                                                                                      | functions and methods returning pointer                                                                                                                    | functions and methods returning pointer                                                                                                                    | functions and methods returning pointer                                                                                                                    | functions and methods returning pointer                                                                                                                    |
| forking a repository (GitHub), 174                                                                       | and error, 134                                                                                                                                             | and error, 134                                                                                                                                             | and error, 134                                                                                                                                             | and error, 134                                                                                                                                             |
| formatting issues, fixing in Go code, 23                                                                 | Go Playground, 222                                                                                                                                         | Go Playground, 222                                                                                                                                         | Go Playground, 222                                                                                                                                         | Go Playground, 222                                                                                                                                         |
| Fowler, Martin, xi, 129, 167                                                                             | GoClipse plugin for Eclipse, 225                                                                                                                           | GoClipse plugin for Eclipse, 225                                                                                                                           | GoClipse plugin for Eclipse, 225                                                                                                                           | GoClipse plugin for Eclipse, 225                                                                                                                           |
| functional cohesion, 198                                                                                 | Hello World program in Go versus C#, 196                                                                                                                   | Hello World program in Go versus C#, 196                                                                                                                   | Hello World program in Go versus C#, 196                                                                                                                   | Hello World program in Go versus C#, 196                                                                                                                   |
| functional programming                                                                                   | installing language, 225                                                                                                                                   | installing language, 225                                                                                                                                   | installing language, 225                                                                                                                                   | installing language, 225                                                                                                                                   |
| in ES6, 48                                                                                               | installing version 1.17,                                                                                                                                   | installing version 1.17,                                                                                                                                   | 5                                                                                                                                                          | installing version 1.17,                                                                                                                                   |
| in Python, 50                                                                                            | money_test.go file, 25                                                                                                                                     | money_test.go file, 25                                                                                                                                     | money_test.go file, 25                                                                                                                                     | money_test.go file, 25                                                                                                                                     |
|                                                                                                          | package management, 6                                                                                                                                      | package management, 6                                                                                                                                      | package management, 6                                                                                                                                      | package management, 6                                                                                                                                      |
| G                                                                                                        | packages and modules in, 63-70                                                                                                                             | packages and modules in, 63-70                                                                                                                             | packages and modules in, 63-70                                                                                                                             | packages and modules in, 63-70                                                                                                                             |
| Git,                                                                                                     | committing changes, 70 creating a package,                                                                                                                 | committing changes, 70 creating a package,                                                                                                                 | committing changes, 70 creating a package,                                                                                                                 | committing changes, 70 creating a package,                                                                                                                 |
| centralized server all developers connect to, 171 committing code changes to, 23, 40 git log command, 24 | 66-68 encapsulation, 68 modules, 64-66 removing redundancy in                                                                                              | 66-68 encapsulation, 68 modules, 64-66 removing redundancy in                                                                                              | 66-68 encapsulation, 68 modules, 64-66 removing redundancy in                                                                                              | 66-68 encapsulation, 68 modules, 64-66 removing redundancy in                                                                                              |
|                                                                                                          | tests, resulting structure of code, 70                                                                                                                     | tests, resulting structure of code, 70                                                                                                                     | tests, resulting structure of code, 70                                                                                                                     | tests, resulting structure of code, 70                                                                                                                     |
| use as distributed version control 170 4, 171 committing CI scripts to, 185                              | 69                                                                                                                                                         | 69                                                                                                                                                         | 69                                                                                                                                                         | 69                                                                                                                                                         |
| system,                                                                                                  | separating code into packages, 63                                                                                                                          | separating code into packages, 63                                                                                                                          | separating code into packages, 63                                                                                                                          | separating code into packages, 63                                                                                                                          |
| GitHub,                                                                                                  | Portfolio evaluation                                                                                                                                       | Portfolio evaluation                                                                                                                                       | Portfolio evaluation                                                                                                                                       | Portfolio evaluation                                                                                                                                       |
|                                                                                                          | currency conversion, 97 defining and using                                                                                                                 | currency conversion, 97 defining and using                                                                                                                 | currency conversion, 97 defining and using                                                                                                                 | currency conversion, 97 defining and using                                                                                                                 |
| creating an account, 173 pushing code repository to, 174 storing build artifacts, 172                    | exchange rate vari- able, 98 writing new test to add dollars and                                                                                           | exchange rate vari- able, 98 writing new test to add dollars and                                                                                           | exchange rate vari- able, 98 writing new test to add dollars and                                                                                           | exchange rate vari- able, 98 writing new test to add dollars and                                                                                           |
| verifying an account, 174 GitHub Actions build server and agents provided checkout action, 181           | euros, 96 process, 202 profiling code, 200                                                                                                                 | euros, 96 process, 202 profiling code, 200                                                                                                                 | euros, 96 process, 202 profiling code, 200                                                                                                                 | euros, 96 process, 202 profiling code, 200                                                                                                                 |
| by, 171 general build strategy matrix, 180                                                               | purpose, 201 refactor phase, cleaning up first                                                                                                             | purpose, 201 refactor phase, cleaning up first                                                                                                             | purpose, 201 refactor phase, cleaning up first                                                                                                             | purpose, 201 refactor phase, cleaning up first                                                                                                             |
| monthly quota for, 173 running CI scripts for each language, running locally, 190 setup-go action, 182   | running code in Repl.it, 219 setting environment variables, 6 writing CI build scripts for, writing first failing test in, 14 writing first green test, 18 | running code in Repl.it, 219 setting environment variables, 6 writing CI build scripts for, writing first failing test in, 14 writing first green test, 18 | running code in Repl.it, 219 setting environment variables, 6 writing CI build scripts for, writing first failing test in, 14 writing first green test, 18 | running code in Repl.it, 219 setting environment variables, 6 writing CI build scripts for, writing first failing test in, 14 writing first green test, 18 |
| setup-node action, 183                                                                                   | 182-183 writing new test for division, 34 fmt ./… command, 23                                                                                              | 182-183 writing new test for division, 34 fmt ./… command, 23                                                                                              | 182-183 writing new test for division, 34 fmt ./… command, 23                                                                                              | 182-183 writing new test for division, 34 fmt ./… command, 23                                                                                              |
| 186 setup-python action, 184 using to add continuous integration, 173                                    | in, removing duplication in code, 32                                                                                                                       | in, removing duplication in code, 32                                                                                                                       | in, removing duplication in code, 32                                                                                                                       | in, removing duplication in code, 32                                                                                                                       |
|                                                                                                          | tests                                                                                                                                                      | tests                                                                                                                                                      | tests                                                                                                                                                      | tests                                                                                                                                                      |
|                                                                                                          | go                                                                                                                                                         | go                                                                                                                                                         | go                                                                                                                                                         | go                                                                                                                                                         |
| 171                                                                                                      |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
| GitLab, Go,                                                                                              | go test -v -shuffle command, go test -v ./… command, 15,                                                                                                   | go test -v -shuffle command, go test -v ./… command, 15,                                                                                                   | go test -v -shuffle command, go test -v ./… command, 15,                                                                                                   | go test -v -shuffle command, go test -v ./… command, 15,                                                                                                   |
| history of, 227-228                                                                                      | go go                                                                                                                                                      | go go                                                                                                                                                      | go go                                                                                                                                                      | go go                                                                                                                                                      |
| builds for GitHub project, 186                                                                           | go vet ./… command,                                                                                                                                        | go vet ./… command,                                                                                                                                        | go vet ./… command,                                                                                                                                        | go vet ./… command,                                                                                                                                        |
| changing exchange rates, writing new for, 156-159                                                        | go.mod file, 6                                                                                                                                             | go.mod file, 6                                                                                                                                             | go.mod file, 6                                                                                                                                             | go.mod file, 6                                                                                                                                             |
| conversions                                                                                              | GO111MODULE` environment variable,                                                                                                                         | GO111MODULE` environment variable,                                                                                                                         | GO111MODULE` environment variable,                                                                                                                         | GO111MODULE` environment variable,                                                                                                                         |
| making hashmap of exchange                                                                               | gocyclo tool, 200                                                                                                                                          | gocyclo tool, 200                                                                                                                                          | gocyclo tool, 200                                                                                                                                          | gocyclo tool, 200                                                                                                                                          |
| writing new test to add dollars and                                                                      |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
|                                                                                                          | GOPATH                                                                                                                                                     | GOPATH                                                                                                                                                     | GOPATH                                                                                                                                                     | GOPATH                                                                                                                                                     |
| wons, 107                                                                                                |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
| rates, 108                                                                                               |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
|                                                                                                          | 6, 182                                                                                                                                                     | 6, 182                                                                                                                                                     | 6, 182                                                                                                                                                     | 6, 182                                                                                                                                                     |
|                                                                                                          | environment variable, 6, 182                                                                                                                               | environment variable, 6, 182                                                                                                                               | environment variable, 6, 182                                                                                                                               | environment variable, 6, 182                                                                                                                               |
|                                                                                                          | go run command, 65 159                                                                                                                                     | go run command, 65 159                                                                                                                                     | go run command, 65 159                                                                                                                                     | go run command, 65 159                                                                                                                                     |
| cur- rency, using Portfolio, 45                                                                          |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
| 1                                                                                                        |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
| adding two Money entities in                                                                             |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
| brief                                                                                                    | 182 test -v command, 15                                                                                                                                    | 182 test -v command, 15                                                                                                                                    | 182 test -v command, 15                                                                                                                                    | 182 test -v command, 15                                                                                                                                    |
|                                                                                                          | test command, 65                                                                                                                                           | test command, 65                                                                                                                                           | test command, 65                                                                                                                                           | test command, 65                                                                                                                                           |
|                                                                                                          | 201                                                                                                                                                        | 201                                                                                                                                                        | 201                                                                                                                                                        | 201                                                                                                                                                        |
| currency                                                                                                 |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
| same                                                                                                     |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |                                                                                                                                                            |
|                                                                                                          | tests                                                                                                                                                      | tests                                                                                                                                                      | tests                                                                                                                                                      | tests                                                                                                                                                      |

<!-- PDF_PAGE: 273 -->

# PDF p. 273

## H

|                                                                                        | committing changes, 87                                                                                                                         |    |
|----------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|----|
| hashmap of currency exchange rates, 105-113                                            | CommonJS, 75 ESModules, 78                                                                                                                     |    |
| I                                                                                      | improving our tests, 79-87 separating code into modules, 73-75 UMD (universal module definition), 77 need to install specific compiler, inter- |    |
| IDEs (integrated development environments),                                            |                                                                                                                                                |    |
| 3, 224                                                                                 | no                                                                                                                                             |    |
| Eclipse, 225                                                                           | preter, or runtime for, 225                                                                                                                    |    |
| IntelliJ IDEA, 224                                                                     | package management, 7                                                                                                                          |    |
| Visual Studio Code, 224                                                                |                                                                                                                                                |    |
| immediately invoked function expression                                                | Portfolio evaluation                                                                                                                           |    |
| (IIFE), 77                                                                             | currency conversion, 99 defining and using exchange                                                                                            |    |
| immutability, 68                                                                       | rate vari- able, 99                                                                                                                            |    |
| import statement in Python module, 90                                                  | writing new test to add dollars and                                                                                                            |    |
| including, importing, or requiring production code in test code, 58                    | euros, 98 process, 208                                                                                                                         |    |
| independence of tests, 164                                                             | code,                                                                                                                                          |    |
| inheritance, prototype-based,                                                          | profiling 202 purpose, 206                                                                                                                     | 84 |
| init function (Go), 157 21                                                             | refactor phase, cleaning                                                                                                                       |    |
| __init__ function (Python),                                                            | up first tests in, 23 refactoring code to give Bank, Portfolio,                                                                                |    |
| inline variables, 39                                                                   | and                                                                                                                                            |    |
| instability of a component,                                                            | Money specific responsibilities, 140-147                                                                                                       |    |
| 196 integrated development                                                             | refactoring code, inlining call to times method, 39                                                                                            |    |
| environments (see IDEs)                                                                | removing duplication, 32                                                                                                                       |    |
| IntelliJ IDEA, 224                                                                     | setting up development environment, 6 testing libraries used with, 7                                                                           |    |
| interdependency between tests, 162 interface dependency, 205                           | test_money.js file, 26 183                                                                                                                     |    |
|                                                                                        | writing CI build scripts                                                                                                                       |    |
| interfaces in Go, 120                                                                  | for, writing first failing test in, writing first green test in, 19                                                                            |    |
| nil values stored in, 137                                                              | 15 writing new test for division,                                                                                                              |    |
| J 1                                                                                    |                                                                                                                                                |    |
|                                                                                        | 36                                                                                                                                             |    |
| JavaScript,                                                                            | cur- JSHint, 202                                                                                                                               |    |
| adding two Money entities in same rency, using Portfolio, 47 brief history of, 228-232 | K Kaashoek, M. Frans, 210 Kersey, Jim, xxvi KeyError (Python),                                                                                 |    |
| builds for GitHub project, 187 changing exchange rates, writing new tests for, 159-162 | 112                                                                                                                                            |    |
| currency conversions                                                                   |                                                                                                                                                |    |
| making hashmap of exchange rates, 109                                                  | L lambda expressions                                                                                                                           |    |
| writing test converting dollars to wons, 109                                           | in Python introduction and removal in uate, 212                                                                                                |    |
| engine, installing, 225                                                                | Portfolio.eval- limitation of lambdas, 213                                                                                                     |    |
| Enide plugin for Eclipse, 225 error handling for missing exchange                      | mapping Money objects to converted 101                                                                                                         |    |
| 121-123                                                                                | value,                                                                                                                                         |    |
|                                                                                        | compile and runtime tools,                                                                                                                     |    |
| in, 73-88                                                                              | language 225-226                                                                                                                               |    |
| AMD (asynchronous module                                                               | language compilers, 181                                                                                                                        |    |
| tion), 76                                                                              |                                                                                                                                                |    |
| modules                                                                                | installing,                                                                                                                                    |    |
| defini-                                                                                |                                                                                                                                                |    |
|                                                                                        | rates,                                                                                                                                         |    |

|

<!-- PDF_PAGE: 274 -->

# PDF p. 274

| leaky abstractions, 130                                                         | committing code changes, 23                                               |
|---------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| reducing in Portfolio.evaluate in JavaScript, 207                               | final implementations in Go, JavaScript, and Python, 25-27                |
| LeetCode, 220                                                                   | green phase, writing first passing tests,                                 |
| let keyword (JavaScript), 16                                                    | 17-21                                                                     |
| line coverage, 60                                                               | red phase, writing first failing tests, 13-17                             |
| logical coupling, 21                                                            | red-green-refactor cycle, 11 refactor phase, cleaning up duplication and  |
| M                                                                               | logical coupling, 21-23                                                   |
| main package (Go), 14, 65                                                       | multicurrency money, 29-42                                                |
| map entries with nonexistent keys                                               | allowing division, 34-38                                                  |
| in Go, returning 0 value, 108                                                   | cleaning up the code, 38-40                                               |
| in JavaScript, returning undefined value,                                       | committing code changes, 40 euros, working with, 29-31                    |
| 110                                                                             |                                                                           |
| Martin, Robert C., xi                                                           | features list, 41                                                         |
|                                                                                 | keeping code DRY,                                                         |
| Math.random method (JavaScript), 162                                            | 31-33                                                                     |
| McCabe, Thomas, 195                                                             | N                                                                         |
| methods ECMAScript standard definition of, 37                                   | name mangling (Python), values in Go, 132                                 |
| Python definition of, 38                                                        | 102 nil                                                                   |
| minification of files, 172                                                      | improvement to assertNil                                                  |
| mixed-mode addition of currencies, 43                                           | function, 136 returned by Bank's Convert method, 138                      |
| (see also Portfolio)                                                            | verifying Money pointer is nil, 140                                       |
| designing our new test, 43                                                      | Node.js                                                                   |
| modularization of test and production code, 58                                  | AMD and, 76                                                               |
| module mode (Go v1.13 onwards), 64                                              | engine for JavaScript, 226                                                |
| modules                                                                         | JavaScript flavor provided by, 228 support for ESModules, 78              |
| Go, 64-66                                                                       |                                                                           |
| JavaScript, 73-88 AMD (asynchronous module defini-                              | testing libraries, 7 v14 ("Fermium") or v16,                              |
| tion), 76                                                                       | 6 versions 14 and 16, CI build scripts for Java-                          |
| committing changes,                                                             | 183                                                                       |
| 87                                                                              |                                                                           |
| CommonJS, 75                                                                    | Script,                                                                   |
| ESModules, 78 improving our tests, 79-87                                        | O Object.getOwnPropertyNames method, 84                                   |
| separating code into modules, 73-75 UMD (universal module definition), 77 89-92 | objects equality in Python, 39                                            |
| Python, committing changes, 91                                                  | testing for truth value                                                   |
|                                                                                 | in                                                                        |
| removing redundancy in                                                          | Python, 209 this referring to nearest enclosing object in JavaScript, 146 |
| tests, 91 separating code into modules,                                         |                                                                           |
| 89-91                                                                           | operating systems, 181                                                    |
| entity                                                                          | overflow, 199                                                             |
| Money                                                                           |                                                                           |
| Add method in Go, 201 and,                                                      | P PAAS (platform as a service)                                            |
| add method in JavaScript, 206 dependencies between Bank, Portfolio, 130         | providers, 171 package main (Go), 14 packaging code                       |
| Money pointer as return value for Portfo- lio's Evaluate method in Go, 138      | in Go                                                                     |
| management problem, 12-27                                                       |                                                                           |
| money                                                                           |                                                                           |

|

<!-- PDF_PAGE: 275 -->

# PDF p. 275

| creating a package, 66-68 separating test and production code into packages, 63 test and production code, 57   | refactored to use Bank, committing code changes for, 151 taking currency conversions out of in Java-   |
|----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| Portfolio                                                                                                      | Go code, 200-201                                                                                       |
| parameters actual, associated with                                                                             | Script, 143 taking currency conversions out of in                                                      |
| formal parameters in                                                                                           | Python, 148                                                                                            |
| as a service (PAAS) providers, 171                                                                             |                                                                                                        |
| Python method calls, 150                                                                                       | principle of least surprise, 210                                                                       |
| missing, for methods in JavaScript, 144                                                                        | private scope for functions and variables,                                                             |
| patch feature (Git), 170                                                                                       | Python and, 102                                                                                        |
| platform                                                                                                       | process, 199                                                                                           |
| pointers                                                                                                       | in Go code, 202                                                                                        |
| dereferencing, 136                                                                                             | in JavaScript code, 208                                                                                |
| functions returning in Go, 134                                                                                 | in Python code, 212                                                                                    |
| Money pointer as return value for Portfo-                                                                      | production code no dependency on test code,                                                            |
| lio's Evaluate method in Go, 138 Money pointer returned by Bank's Convert                                      | 56 profile, 194-198                                                                                    |
| method, 135                                                                                                    | coupling, 195                                                                                          |
| Money pointer in Go, 136                                                                                       | cyclomatic                                                                                             |
| nil                                                                                                            | complexity, 195                                                                                        |
| Bank as dependency of Evaluate method in                                                                       | JavaScript code, 202                                                                                   |
| Go, 138 dependencies between Bank, Money,                                                                      | Python code, 208 succinctness, 196                                                                     |
| and, 130                                                                                                       | Project Root folder, 2                                                                                 |
| Evaluate method in Go, cyclomatic com-                                                                         | prototype-based inheritance (JavaScript),                                                              |
| plexity, 200                                                                                                   | 84 purpose, 198-199                                                                                    |
| Evaluate method in Go, simplifying through Add method in Money, 201                                            | cohesion of code, 198 completeness of code, 198                                                        |
| evaluate method in JavaScript, reducing                                                                        | in Go code, 201                                                                                        |
| leaky abstraction, 207                                                                                         | in JavaScript code,                                                                                    |
| evaluate method in Python,                                                                                     | 206 in Python code, 210                                                                                |
| cyclomatic                                                                                                     | code repository to                                                                                     |
| complexity, 209                                                                                                | pushing GitHub, 174                                                                                    |
| evaluate method in Python, refactoring, 212 evaluating, 95-103                                                 | Pytest, pytest-random-order plugin, 164 Python, 1                                                      |
| committing changes, 103 103                                                                                    | adding two Money entities in same cur- rency, using Portfolio, 49                                      |
| current state and features,                                                                                    |                                                                                                        |
| in Go, 96                                                                                                      | brief history of, 232-233 builds for GitHub project,                                                   |
| in Python,                                                                                                     | changing exchange tests                                                                                |
| in JavaScript, 98                                                                                              | 188 rates, writing new                                                                                 |
| 100                                                                                                            |                                                                                                        |
| mixing money, 95                                                                                               | for, 162-164                                                                                           |
| mixed-mode addition of currencies, 44-52                                                                       | currency conversions dictionary to store exchange rates,                                               |
| adding two Money entities in same cur- rency in Go, 45                                                         | 111 new test for addition of dollars and                                                               |
| adding two Money entities in same cur- rency in JavaScript, 47                                                 | wons, 111 development environment setup for, 7                                                         |
| adding two Money entities in same cur- rency in Python, 49                                                     | error handling for missing exchange rates, 124-127                                                     |
|                                                                                                                | functional programming support, 51                                                                     |
| committing code changes, 51 features list, 52                                                                  | installing language and its tools for                                                                  |
|                                                                                                                | particu-                                                                                               |
| conversions and, 129                                                                                           | lar OS, 226                                                                                            |
| monetary                                                                                                       |                                                                                                        |

|

<!-- PDF_PAGE: 276 -->

# PDF p. 276

| modules in, 89-92                                                     | regression failures, tests as bulwark against, 132                                 |
|-----------------------------------------------------------------------|------------------------------------------------------------------------------------|
| committing changes, 91                                                | relatedness of code, 198                                                           |
| removing redundancy in tests, 91                                      | REPLs (Read-Eval-Print Loops), online,                                             |
| separating code into modules, 89-91                                   | 217-223                                                                            |
| Portfolio evaluation                                                  | benefits of using, 217                                                             |
| currency conversion, 101                                              | caveats to using, 218                                                              |
| defining and using exchange rate vari-                                | CoderPad, 221                                                                      |
| able, 102                                                             | comprehensive list of, 223                                                         |
| failed assertion, writing better error mes-                           | Go Playground, 222                                                                 |
| sage for, 100                                                         | LeetCode, 220                                                                      |
| writing new test to add dollars and                                   | Repl.it, 219                                                                       |
| euros, 100                                                            | require statement (JavaScript), 15, 74                                             |
| process, 212                                                          | RequireJS, 76                                                                      |
| profiling code, 208                                                   | rest parameter syntax, 49                                                          |
| purpose, 210                                                          | retrospective                                                                      |
| PyDev plugin, 225                                                     | benefits of, 193                                                                   |
| Python 3, 7                                                           | dimensions of, 194                                                                 |
| refactor phase, cleaning up first tests in, 23                        | process, 199                                                                       |
| refactoring code to give Bank, Portfolio,                             |                                                                                    |
| and Money specific responsibilities, 147-150                          | profile, 194-198 purpose, 198-199                                                  |
| refactoring code, object equality, 39                                 | return types (JavaScript), 19                                                      |
| removing duplication, 33                                              | RGR (see red-green-refactor cycle) runAllTests method, calling setup function      |
| test_money.py file, 26 writing CI build scripts for,                  | before each test, 161 224                                                          |
| 184 writing first failing test in, 16                                 | runtime environment (RTE),                                                         |
| writing first green test in, 20                                       | runtime JavaScript engines, 225                                                    |
| writing new test for division, 37                                     |                                                                                    |
| python py/test_money.py -v command, 185                               |                                                                                    |
|                                                                       | S                                                                                  |
| R red-green-refactor cycle, 11                                        | Saltzer, Jerome H., 210 separation of concerns, 55-59 modularization of test code, |
| green phase, writing first test, 17-21 modifying to improve tests, 81 | and production 58 test and production code, 55                                     |
| red phase, first failing test, 13-17                                  | dependency injection,                                                              |
| refactor phase, cleaning up first                                     | 57 packaging and deployment,                                                       |
| tests in, 21-23                                                       | 57 unidirectional dependency,                                                      |
| function                                                              | 56 module management, 76                                                           |
| reduce                                                                | server-side setup function, calling manually before                                |
| using on arrays in JavaScript, 48 using on arrays in Python, 51       | each test in runAllTests, 161                                                      |
| redundancy, removing from test code, 59                               | shared state in Go, 139, 157                                                       |
| in Go, 69                                                             | ensuring proper initialization before each                                         |
| in JavaScript,                                                        |                                                                                    |
| 80 in Python, 91                                                      | text, 158 setting up/tearing between tests, 159                                    |
| Reflect object (JavaScript), 83                                       | 3                                                                                  |
|                                                                       | down shells,                                                                       |
| reflection                                                            | -shuffle flag, for go test command, 159 155                                        |
| using to execute tests in JavaScript, 83                              | side effects between existing tests,                                               |
| using to find tests automatically in Java-                            | in Go, 158                                                                         |
| Script, 84                                                            | in JavaScript,                                                                     |
| regression, 33                                                        | 160                                                                                |

|

<!-- PDF_PAGE: 277 -->

# PDF p. 277

```text
        discovering by randomizing test order,             discovering and running tests automati‐
           162                                                 cally, 83
    in Python, 163                                         producing output for successful tests, 85
    test doubles introducing, 205                          removing redundancy, 80
simplicity of code, 194                                    running all tests when assertion fails, 86
smelly code, 127                                       isolation in Python, 163
software entropy, 167                                  providing safety in later refactoring and
Spolsky, Joel, 130                                         design, 131
SSH, using to interact with GitHub, 174                removing redundancy, 59
stateless code, 205                                        (see also redundancy, removing from
__str__ method, 101                                            test code)
structs, equality comparisons on Go, 69            text editors, 3
succinctness of code, 196                          this (in JavaScript), 145
    testing in Go, 201                             throw keyword (JavaScript), 144
                                                   transformation priority premise (TPP), 107
T                                                  transpilers, 172
                                                   try … catch … finally construct (JavaScript),
TableDrivenTests in Go, 159
TDD Project Root folder, 2                             144
tedium, removing, 3                                TypeError (JavaScript), 19
test and production code, 55-58                    TypeError (Python), 20
    dependency injection, 57
    modularization, 58                             U
    packaging and deployment, 57                   UMD (universal module definition), 77
    unidirectional dependency, 56                     using to export and import Money class, 77
test doubles, 205                                  undefined error (Go runtime), 18
test order, 155-165                                undefined values (JavaScript), 110
    in Go, 157                                        currency conversions resulting in, 123
        randomizing run order, 159                    missing method parameters as, 144
        side effects between existing tests, 158   underflow, 199
    in JavaScript                                  unidirectional dependency, 56
        randomizing run order, 162                 unit tests
        side effects between existing tests, 160      automated, in TDD, xi
    in Python, 163                                    deliberately breaking, 81
        randomizing run order, 164                    writing new and refactoring existing unit
test-driven development (TDD)                             tests, 131
    automated unit testing, xi                     unittest package (Python), 16
    demise of, 213
    development environment setup, 1-8
    red-green-refactor cycle, 11-12
                                                   V
                                                   van Rossum, Guido, 232
TestCase superclass (Python), 16                   version control systems, 170
tests                                                  versus artifact repositories, 172
    automated, prerequisite for CI, 168            vet command (Go), 201
    benefits of writing new tests when develop‐    Visual Studio Code, 224
        ment has been done, 155
    brittleness from unneeded dependency
        between, 158                               W
    completeness of, 198                           Watson, Arthur, 195
    improving for JavaScript, 79-87
        adding test class and test methods, 80


                                                                                           Index   |   245
```

<!-- PDF_PAGE: 278 -->

# PDF p. 278

Y YAML, CI scripts in, 179

Z zero, division by, 199

<!-- PDF_PAGE: 279 -->

# PDF p. 279

## About the Author

Saleem  Siddiqui is  a  software  developer,  trainer,  speaker,  and  author.  Through  a career spanning a few tech boom-and-bust cycles, he's delivered software for healthcare, retail, government, finance, and pharmaceutical sectors as a part of teams large and  small.  He  has  made  several  unorthodox,  unrepeated,  and  mostly  unrepentant mistakes in software and is eager to share the lessons thus learned with others.

Saleem enjoys that his work takes him the world over. He often writes about his experiences, occasionally in third person.

## Colophon

The  animal  on  the  cover  of Learning  Test-Driven  Development is  the  desert  finch (Rhodopechys obsoleta) . This sandy-brown bird can be identified by its unique wings, which have flashes of bright pink and silver. It has an average wingspan of ten inches, a  stout  black  bill,  and  black-and-white  flight  feathers.  The  male  is  slightly  brighter than the female, but otherwise all adults are similar in color pattern.

Usually found in the Canary Islands, across North Africa, the Middle East, and into Central  Asia,  the  desert  finch  is  largely  residential  with  only  some  populations migrating elsewhere for the winter. As a desert resident, the desert finch can be found in areas of the desert where water is more readily available. It has also been spotted congregating  near  rural  and  remote  human  settlements  and  feeding  on  seeds  and small insects, while in large flocks of its own species or mixed finch flocks. Typically found  nesting  in  trees,  the  female  lays  about  4-6  pale  green,  lightly  speckled  eggs every breeding season.

The desert finch was thought to be an evolutionarily modern species. However, in the early part of this century, studies of its mitochondrial DNA revealed that the desert finch is a relatively ancient breed: about six million years old. It's the ancestor of other finch species. This fact makes the desert finch a particularly suitable animal to feature on the cover of this book. Test-driven development is also a historically old practice, even though it is often thought of as something newfangled and gimmicky!

Currently,  the  conservation  status  of  the  desert  finch  is  of  least  concern  but  these unique birds still face the danger of population decline due to loss of habitat, use of pesticides, and window collisions. Many of the animals on O'Reilly covers are endangered; all of them are important to the world.

The cover illustration is by Susan Thompson, based on a black-and-white engraving from  Lydekker's Royal  Natural  History .  The  cover  fonts  are  Gilroy  Semibold  and Guardian Sans. The text font is Adobe Minion Pro; the heading font is Adobe Myriad Condensed; and the code font is Dalton Maag's Ubuntu Mono.

<!-- PDF_PAGE: 280 -->

# PDF p. 280

## O'REILLY

## There's much more where this came from. There's much more

Experience books, videos, live online training courses, and more from O'Reilly and our 200+ partners-all in one place.

Learn more at oreilly.com/online-learning

### Visual source notes

O’Reilly publisher advertising on the final page. No book content.

[Original PDF p. 280 — asset-58-p0280 no Drive](https://drive.google.com/file/d/1W0scalF93wK1ZaD5byc-BCFnG5fmzaFO/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-58-p0280.png`
