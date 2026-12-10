# Modules in Python

<!-- PDF_PAGE: 121 -->

# PDF p. 121

## CHAPTER 7

## Modules in Python

A module is a file containing Python definitions and statements.

[-The Python Tutorial](https://oreil.ly/NiHEn)

In this chapter, we'll do a few things to improve the organization of our Python code. We'll separate our test code from our production code using modules. We'll see how the scoping and import rules in Python help us ensure the dependencies in our code are correct. Finally, we'll remove a redundant test from our code, making things compact and meaningful.

## Separating Our Code into Modules

We have production code for Money and Portfolio right next to our test code in the same file. We need to separate this code into individual source files.

Let's first create two new files named money.py and portfolio.py in the same folder as test\_money.py . Our folder structure looks like this:

py ├── money.py ├── portfolio.py └── test\_money.py

We move the code for Money and Portfolio classes to money.py and portfolio.py , respectively. This code segment shows the complete contents of portfolio.py after this code relocation:

### Original PDF monospaced lines

```text
py
├── money.py
├── portfolio.py
└── test_money.py
```

<!-- PDF_PAGE: 122 -->

# PDF p. 122

```
import functools import operator class Portfolio : def __init__ (self): self.moneys = [] def add(self, *moneys): self.moneys.extend(moneys) def evaluate(self, currency): total = functools.reduce(operator.add, map( lambda m: m.amount, self.moneys), 0) return Money(total, currency)
```

Notice  that  we  carry  the  two import statements  along  with  the  code  for  the Portfolio class, because Portfolio uses functools and operator .

The  file money.py ,  not  shown  here,  similarly  contains  the Money class  and  its methods.

When we run our tests now, we get our old friend, NameError arising from our tests:

```
  File "/Users/saleemsiddiqui/code/github/saleem/tdd-project/py/test_money.py",
          line 22, in testAddition
    fiveDollars = Money(5, "USD")
NameError: name 'Money' is not defined
```

We realize that the test class is dependent on both Money and Portfolio ,  so we add these import statements at the top of test\_money.py :

```
from money import Money
from portfolio import Portfolio
```

Ah-we now get NameError: name 'Money' is not defined from within Portfo lio !  A quick look at portfolio.py shows that it depends on Money ,  too. So we add from money import Money to  the  top  of portfolio.py and all tests become green. Yay!

Moving code around and adding import statements  makes  the  dependency  tree  of our code clearer. Figure 7-1 shows the dependency diagram of our code.

|

### Original PDF monospaced lines

```text
import functools
import operator
```

```text
class Portfolio:
    def __init__(self):
        self.moneys = []
```

```text
def add(self, *moneys):
    self.moneys.extend(moneys)
```

```text
def evaluate(self, currency):
    total = functools.reduce(operator.add,
                             map(lambda m: m.amount, self.moneys), 0)
    return Money(total, currency)
```

<!-- PDF_PAGE: 123 -->

# PDF p. 123

Figure 7-1. The dependency diagram of our Python code after separating it into three source files



## Removing Redundancy in Tests

We currently have two tests for multiplication, and one each for division and addition. The two tests for multiplication test the same functionality in the Money class. This is a bit of duplication we can do without. Let's delete the testMultiplicationIn Dollars and shorten the name of the other test to testMultiplication . The resulting  symmetry-three  tests  for  the  three  features  (multiplication,  division,  and addition) where each test uses a different currency (euros, wons, and dollars respectively)-is both compact and elegant.

## Committing Our Changes

We  have  added  a  couple  of  new  files  and  partitioned  code among them. This is an especially opportune moment to commit our changes to our local Git repository:



```
git add . git commit -m "refactor: moved Money and Portfolio classes their own Python files" The output of these two commands should validate our changes: [main c917e7c] refactor: moved Money and Portfolio classes their own Python files 3 files changed, 30 insertions(+), 33 deletions(-) create mode 100644 py/money.py create mode 100644 py/portfolio.py
```

|

### Original PDF monospaced lines

```text
git add .
git commit -m "refactor: moved Money and Portfolio classes their own Python files"
```

```text
[main c917e7c] refactor: moved Money and Portfolio classes their own Python files
 3 files changed, 30 insertions(+), 33 deletions(-)
 create mode 100644 py/money.py
 create mode 100644 py/portfolio.py
```

### Visual source notes

Python: TestMoney tests Money and Portfolio and extends unittest.TestCase. Portfolio uses Money and standard-library functools.reduce and operator.add.

Git logo marks a source-control step in the example.

[Original PDF p. 123 — asset-32-p0123 no Drive](https://drive.google.com/file/d/1LnmeY7aDbEISLzE1CmaNmuLlKss5R3z4/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-32-p0123.png`

<!-- PDF_PAGE: 124 -->

# PDF p. 124

## Where We Are

In this chapter, we separated Money and Portfolio into their own source files, which in Python, makes them their own modules. The separation ensures that the dependency from test code to production code is explicit and that there is no dependency in the other direction.

We also removed an extraneous test, thereby simplifying our code.



The  code  for  this  chapter  is  in  a  branch  named  'chap07'  in  the GitHub repository.

### Visual source notes



Preface’s green lizard icon identifying a practical tip.
