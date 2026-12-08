# Portfolio

<!-- PDF_PAGE: 75 -->

# PDF p. 75

Penny wise and dollar foolish. 1 -Tired proverb

We can multiply and divide amounts in any one currency by numbers. Now we need to add amounts in multiple currencies.

```
5 USD x 2 = 10 USD 10 EUR x 2 = 20 EUR 4002 KRW / 4 = 1000.5 KRW 5 USD + 10 EUR = 17 USD 1 USD + 1100 KRW = 2200 KRW Remove redundant Money multiplication tests
```

In this chapter, we'll deal with the mixed-mode addition of currencies.

## Designing Our Next Test

To test-drive the next feature-5 USD + 10 EUR = 17 USD-it's enlightening to first sketch out how our program will evolve. TDD plays nicely with software design, contrary to prevailing myths!

The feature, as described in our feature list, says that 5 dollars and 10 euros should add up to 17 dollars, assuming we get 1.2 dollars for exchanging one euro.

1 Or, to unfurl the brows of my many and dear British friends, 'Penny wise and pound foolish'!

## CHAPTER 3 Portfolio

<!-- PDF_PAGE: 76 -->

# PDF p. 76

However, it's equally true that:

`1 EUR + 1 EUR = 2.4 USD`

Or, rather obviously:

`1 EUR + 1 EUR = 2 EUR`

An epiphany! When we add two (or more) Money entities, the result can be expressed in any currency, as long as we know the exchange rate between all currencies involved (i.e., from the currency of each Money into the currency in which we want to express the result). This is true even if all the currencies involved are the same-as in the last example, which is just one particular case out of many.



Test-driven  development  gives  us  an  opportunity  to  pause  after each RGR cycle and design our code intentionally.

We realize that 'adding dollars to dollars results in dollars' is an oversimplification. The general principle is that adding Money entities in different currencies gives us a Portfolio ,  which  we  can  then  express  in  any  one  currency  (given  the  necessary exchange rates between currencies).

Did  we  just  introduce  a  new  entity: Portfolio ?  Y ou  bet!  It's  vital  to  let  our  code reflect  the  realities  of  our  domain.  We're  writing  code  to  represent  a  collection  of stock holdings, for which the correct term is portfolio . 2

When we add two or more Money entities, we should get a Portfolio . We can extend this domain model by saying that we should be able to evaluate a Portfolio in any specific currency . These nouns and verbs give us an idea about the new abstractions in our code, which we'll drive out through tests.



Analysis of the problem domain is an effective way to discover new entities, relationships, functions, and methods.

Given this new realization, let's add the simpler case of adding two Money entities in the same currency first, deferring the case of multiple currencies until later:

2 Are there other entities that we should have in addition to 'Money'? Possibly. However, the 'Money' abstraction meets our current needs. We'll add one more entity in Chapter 11, when its time comes.

### Visual source notes



Preface’s green lizard icon identifying a practical tip.

<!-- PDF_PAGE: 77 -->

# PDF p. 77

```
5 USD x 2 = 10 USD 10 EUR x 2 = 20 EUR 4002 KRW / 4 = 1000.5 KRW 5 USD + 10 USD = 15 USD 5 USD + 10 EUR = 17 USD 1 USD + 1100 KRW = 2200 KRW Remove redundant Money multiplication tests
```

Let's  build this feature: adding Money entities  together.  We'll  start  with  a  test  to  add two Money entities in the same currency, using the Portfolio as a new entity.

## Go

Here's our new test, TestAddition , which we add after the existing tests in money\_test.go :

```
func TestAddition(t *testing.T) { var portfolio Portfolio var portfolioInDollars Money fiveDollars := Money{amount: 5, currency: "USD"} tenDollars := Money{amount: 10, currency: "USD"} fifteenDollars := Money{amount: 15, currency: "USD"} portfolio = portfolio.Add(fiveDollars) portfolio = portfolio.Add(tenDollars) portfolioInDollars = portfolio.Evaluate("USD") assertEqual(t, fifteenDollars, portfolioInDollars) }
```

- Declaring an empty Portfolio struct
- Adding a Money struct to the Portfolio struct
- Adding a second Money struct
- Evaluating the Portfolio struct to get a Money struct
- Comparing the result of the evaluation with the expected Money struct

Notice  that  we  have  declared  the portfolio and portfolioInDollars variables explicitly,  to  emphasize  their  types.  The  verbosity  makes  things  clear  to  us  as  we proceed.

|

OO



### Original PDF monospaced lines

```text
func TestAddition(t *testing.T) {
    var portfolio Portfolio
    var portfolioInDollars Money
```

```text
fiveDollars := Money{amount: 5, currency: "USD"}
tenDollars := Money{amount: 10, currency: "USD"}
fifteenDollars := Money{amount: 15, currency: "USD"}
```

```text
portfolio = portfolio.Add(fiveDollars)
portfolio = portfolio.Add(tenDollars)
portfolioInDollars = portfolio.Evaluate("USD")
```

```text
    assertEqual(t, fifteenDollars, portfolioInDollars)
}
```

### Visual source notes



Go language marker, shown as the Go gopher.

<!-- PDF_PAGE: 78 -->

# PDF p. 78

Of course, in our current simple case, the currency is always the same, so exchange rates don't (yet) become a concern. Let's walk before we run!

By  now,  we're  very  accustomed  to  errors  like undefined:  Portfolio .  Let's  speed ahead and implement the barest possible type Portfolio to get beyond these errors. Here's what it looks like, added to the end of money\_test.go :

```
type Portfolio []Money func (p Portfolio) Add(money Money) Portfolio { return p } func (p Portfolio) Evaluate(currency string ) Money { return Money{amount: 15, currency: "USD"} }
```

We declare  a  new  type Portfolio as  an  alias  for  a  slice  of Money structs.  We  then define the two missing methods: Add and Evaluate . The signatures of these methods are suggested by the failing test we wrote. The implementation is the least possible code  to  get  the  test  to  pass-including  the  'silly'  hardcoded Money that Evaluate returns.

In an earlier round of red-green-refactor, we recognized the subtle duplication in the test and production code and used it to change the 'silly' implementation to a more correct one. Where is the duplication in this case? Yep: it's the '15' that's in both the test and production code.

We  should  replace  the  hardcoded 15 in Evaluate method  with  code  that  actually sums up the amount in the Money structs:

func (p Portfolio) Evaluate(currency string ) Money { total := 0.0 for \_, m := range p { total = total + m.amount } return Money{amount: total, currency: currency} } Hmm… our TestAddition fails with an assertion failure: ... Expected {amount:15 currency:USD} Got {amount:0 currency:USD} Ah! We are iterating over an empty slice. We made the correct change to Evaluate , but our Add method still has a trivial ('silly') implementation. Let's fix that, too: func (p Portfolio) Add(money Money) Portfolio { p = append(p, money) return p } The test is now green.

|

### Original PDF monospaced lines

```text
func (p Portfolio) Add(money Money) Portfolio {
    return p
}
```

```text
func (p Portfolio) Evaluate(currency string) Money {
    return Money{amount: 15, currency: "USD"}
}
```

```text
func (p Portfolio) Evaluate(currency string) Money {
    total := 0.0
    for _, m := range p {
        total = total + m.amount
    }
    return Money{amount: total, currency: currency}
}
```

```text
func (p Portfolio) Add(money Money) Portfolio {
    p = append(p, money)
    return p
}
```

<!-- PDF_PAGE: 79 -->

# PDF p. 79

We know that the currency in  the Money struct returned by Evaluate has the same value as whatever was passed in as the first (and only) parameter to that method. This is  obviously  not  the  right  implementation:  it  only  works  because  our  test  uses  two Money structs that both have the same currency, and then calls Evaluate also with the same currency.

Should we test-drive our way to removing this 'silly' behavior of our code or use our 'refactoring budget' (now that we have green tests) to do it?

There is no one-size-fits-all answer. TDD allows us to define for ourselves how fast we want to go. In our case, we have good reason to defer fixing the 'silly' behavior of our code.

We know that when we Evaluate a Portfolio containing Money structs with different currencies,  we'll  have  to  use  exchange  rates-a  concept  we  haven't  defined  yet.  We also know that we have an item on our to-do list-5 USD + 10 EUR = 17 USD-that will compel us to test-drive this mixed-currency feature. Therefore, we can defer the change for  a  bit:  the  'silly'  implementation  survives  to  see  another  day.  Or  maybe another 10 minutes.

## JavaScript

Here's our new test for adding two Money objects, which we add to the very end of test\_money.js :

```
let fifteenDollars = new Money(15, "USD");
let portfolio = new Portfolio();
portfolio.add(fiveDollars, tenDollars);
assert.deepStrictEqual(portfolio.evaluate("USD"), fifteenDollars);
```

- Declaring an empty Portfolio object
- Adding multiple Money objects with the same currency to this Portfolio object
- Evaluating the Portfolio in the same currency and comparing the result with an expected Money object

In  this  test  case,  the  currency  is  the  same  throughout,  so  exchange  rates  don't  yet become a concern.

By now, we're very accustomed to errors like ReferenceError: Portfolio is not defined .  Let's  speed  ahead  and  implement  the  barest  possible class Portfolio to get beyond the errors and a quick passing test:

```
class Portfolio {
    add(money) {
    }
```



|

### Visual source notes



JavaScript language marker, shown with the Node.js logo.

<!-- PDF_PAGE: 80 -->

# PDF p. 80

```
    evaluate(currency) {
        return new Money(15, "USD");
    }
}
```

We define a new Portfolio class below the preexisting Money class in test\_money.js . We give it the two methods our test demands: add and evaluate .  The signatures of these methods are also evident from our test. In evaluate , we implement the quickfire  solution  that  gets  our  test  to  pass:  always  return  a Money object  representing '15 USD.'

In an earlier round of red-green-refactor, we recognized the subtle duplication in the test and production code and used it to change the trivial ('silly') implementation to a more correct one. Where is the duplication in this case? Yep: it's the '15' that's in both the test and production code.

Now that our tests  pass,  we  should  replace  the  hardcoded 15 in evaluate method with code that actually sums up the amount in the Money objects:

```
    evaluate(currency) {
        let total = this.moneys.reduce( (sum, money) => {
            return sum + money.amount;
          }, 0);
        return new Money(total, currency);
    }
```

We use the reduce function  for  an  array.  We  declare  an  anonymous  function  that adds up the amount of each Money object, thereby reducing the array this.moneys to a single scalar value. We then create a new Money object with this total and the given currency and return it.



ES6  Arrays  are  list-like  objects  whose  prototype  defines  methods like map , reduce , and filter to facilitate a functional programming style.

2

The evaluate function, predictably, results in an error:

```
let total = this .moneys.reduce( (sum, money) => { ^ TypeError: Cannot read properties of undefined (reading 'reduce')
```

Let's define the missing this.moneys array in a new constructor in  the Portfolio class:

```
     constructor() {
         this.moneys = [];
    }
```

|

### Original PDF monospaced lines

```text
let total = this.moneys.reduce( (sum, money) => {
                 ^
```

### Visual source notes



Preface’s green lizard icon identifying a practical tip.

<!-- PDF_PAGE: 81 -->

# PDF p. 81

After adding the constructor, we get an interesting assertion error:

```
AssertionError [ERR_ASSERTION]: Expected values to be strictly deep-equal: + actual - expected Money { +   amount: 0, -   amount: 15, currency: 'USD' }
```

We are iterating  over  an  empty  array.  Our evaluate method and constructor are correct, but our add method is still empty. Let's rectify this shortcoming. We'll use the rest parameter syntax to allow multiple Money s to be added simultaneously:

```
add(...moneys) { this .moneys = this .moneys.concat(moneys); } The test is now green.
```

## Python

Here's our new test for the addition of two Money objects, which we append to our growing list of tests in TestMoney class:

```
def testAddition(self):
  fiveDollars = Money(5, "USD")
  tenDollars = Money(10, "USD")
  fifteenDollars = Money(15, "USD")
  portfolio = Portfolio()
  portfolio.add(fiveDollars, tenDollars)
  self.assertEqual(fifteenDollars, portfolio.evaluate("USD"))
```

- Declaring an empty Portfolio object
- Adding multiple Money objects with the same currency to this Portfolio object
- Evaluating the Portfolio in the same currency and comparing the result with an expected Money object

In this test case, the currency is always the same, so exchange rates don't yet become a concern.

We're now quite accustomed to errors like NameError: name 'Portfolio' is not defined . Let's speed ahead and implement the smallest possible class Portfolio to get beyond these errors to a passing test. We add the new class after the Money class definition in test\_money.py :

|



己

### Original PDF monospaced lines

```text
AssertionError [ERR_ASSERTION]: Expected values to be strictly deep-equal:
+ actual - expected
```

```text
  Money {
+   amount: 0,
-   amount: 15,
    currency: 'USD'
  }
```

```text
add(...moneys) {
    this.moneys = this.moneys.concat(moneys);
}
```

### Visual source notes



Python language marker, shown with the Python logo.

<!-- PDF_PAGE: 82 -->

# PDF p. 82

```
class Portfolio : def add(self, *moneys): pass def evaluate(self, currency): return Money(15, "USD")
```

The Portfolio class has a no-op add method and an evaluate method with a 'silly' implementation that always returns a Money object that's worth '15 USD. ' Just enough code to get a passing test.

In an earlier round of red-green-refactor, we recognized the subtle duplication in the test and production code and used it to change the trivial ('silly') implementation to a more correct one. Where is the duplication here? Yep: it's the '15' that's in both the test and production code.

We can replace  the  hardcoded 15 in  the evaluate method  with  code  that  actually sums up the amount in the Money objects:

```
import functools
import operator
...
class Portfolio:
...
    def evaluate(self, currency):
        total = functools.reduce(
            operator.add, map(lambda m: m.amount, self.moneys))
        return Money(total, currency)
```



- The functools package gives us the reduce function. 0



The operator package gives us the add function.

This code uses Python's functional programming idioms. The best way to understand how total is derived is to unravel the expression from the inside out:

1. We import the packages we need: functools and operator .
2. Using a lambda expression, we map the self.moneys array to a map of only the amount s in each Money object.
3. We  then reduce this map to  a  single  scalar  value,  using  the operator.add operation.
4. We assign this scalar value to the variable named total .
5. We finally create a new Money object using this total and the currency passed in the first (and only) parameter to the evaluate method.

Phew! That one line of functional code sure packs a lot of punch!

### Original PDF monospaced lines

```text
class Portfolio:
    def add(self, *moneys):
        pass
```

```text
def evaluate(self, currency):
    return Money(15, "USD")
```

<!-- PDF_PAGE: 83 -->

# PDF p. 83

Python  has  rich  support  for  functional  programming,  including map , reduce ,  and filter in  the functools package  and  customwritten lambda functions.

We're not done yet: when we run our test, the error message AttributeError: 'Port folio'  object  has  no  attribute  'moneys' reminds  us  of  that.  Let's  add  an \_\_init\_\_ method that initializes this missing attribute in Portfolio :

```
def __init__(self):
    self.moneys = []
```

This gives us a new error: TypeError: reduce() of empty sequence with no ini tial value . We realize two things:

1. The add method in Portfolio is still a no-op. That's why our self.moneys is an empty array.
2. Notwithstanding the above problem, our code should still work with an empty array.

We fix these two shortcomings by the following code changes in Portfolio :

```
def add(self, *moneys): self.moneys.extend(moneys) def evaluate(self, currency): total = functools.reduce( operator.add, map( lambda m: m.amount, self.moneys), 0) return Money(total, currency)
```

- The last parameter to reduce (0 in our case) is the initial value of the accumulated result.

We give the add method its correct implementation: it accumulates any given Money objects in the self.moneys array. And we add an initial value of 0 to our call to func tools.reduce . This ensures that the code works even when there is an empty array.

All tests are now green.

## Committing Our Changes

We have the addition feature implemented for Money entities in the  same currency. This suggests the appropriate message for our next commit to our local Git repository:

A



```
git add .
git commit -m "feat: addition feature for Moneys in the same currency done"
```

|

### Original PDF monospaced lines

```text
def add(self, *moneys):
    self.moneys.extend(moneys)
```

```text
def evaluate(self, currency):
    total = functools.reduce(
        operator.add, map(lambda m: m.amount, self.moneys), 0)
    return Money(total, currency)
```

### Visual source notes



Preface’s green lizard icon identifying a practical tip. | Git logo marks a source-control step in the example.

<!-- PDF_PAGE: 84 -->

# PDF p. 84

We now have three commits in our Git repository.

## Where We Are

We started to tackle the problem of adding different representations of Money .  This new feature requires us to introduce a new entity to our code, which we named Port folio . (Addition of Money entities also requires introduction of exchange rates. Since that is too much to take on all at once, we used a divide-and-conquer strategy to first add two Money entities and evaluate the value of the Portfolio all  in  the same currency.  This  allows  us  to  gently  introduce  the  concepts  of  Portfolio  and  addition  of Money entities.

This divide-and-conquer strategy means our Portfolio is far from finished. It needs to be enhanced to evaluate correctly when the Money entities in it have different currencies, as well as when the currency of evaluation is different.

Also, we can't help noticing that our source code is growing as we accrete tests and features. No surprises there! However, it's getting a bit too long to all be in one file. We need to restructure our code: separating the test code from the production code would be a good start.

For now, let's take a deep breath and celebrate crossing one more item from our feature list, before we pick up the next item.

5 USD x 2 = 10 USD 10 EUR x 2 = 20 EUR 4002 KRW / 4 = 1000.5 KRW 5 USD + 10 USD = 15 USD 5 USD + 10 EUR = 17 USD 1 USD + 1100 KRW = 2200 KRW Remove redundant Money multiplication tests



The  code  for  this  chapter  is  in  a  branch  named  'chap03'  in  the GitHub repository.

### Visual source notes



Preface’s green lizard icon identifying a practical tip.
