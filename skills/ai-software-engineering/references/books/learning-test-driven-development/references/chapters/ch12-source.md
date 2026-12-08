# Test Order

<!-- PDF_PAGE: 187 -->

# PDF p. 187

My journey has always been the balance between chaos and order.

-Philippe Petit

In Chapter 11, we undertook a relatively significant design change by introducing the Bank entity. Both the new test we wrote and the existing tests helped us accomplish this goal.

One feature of the new Bank entity is its ability to accept and store an exchange rate between any pair of currencies. The way we designed (and tested) it-the exchange rates are stored in a hashmap and in the keys formed from the two currencies-gives us reason to believe that we already have the next feature on our list. That feature is to allow exchange rates to be modified .

One way to gain confidence that this feature works is (no prizes for guessing) to write a test to prove it. Why should we write a test when the feature is likely already there? In other words, what could a new test possibly drive, if the development has already been done?

Three answers can be provided to this question:

1. To repeat: a new test would increase our confidence in this feature, even if no new production code is necessary.
2. The new test would serve as executable documentation of this feature.
3. The  test  may  expose inadvertent  interactions between  existing  tests,  thereby prompting us to address them.

## CHAPTER 12 Test Order

<!-- PDF_PAGE: 188 -->

# PDF p. 188

Tests are an effective way to document our code. Because we can (and should) use meaningful names for our tests, and because they lay out in detail what a feature does (as opposed to how it works), tests are an excellent way for newcomers to learn about our code. They can even help us reorient ourselves to our own code when we forget subtle yet significant details about its behavior. And as we shall see, writing new tests can expose problems with existing tests.

Enlightened  by  this  justification  to  write  tests,  let's  turn  our  focus  to  this  possibly implemented-but-not-tested feature on our list:

```
5 USD × 2 = 10 USD 10 EUR × 2 = 20 EUR 4002 KRW / 4 = 1000.5 KRW 5 USD + 10 USD = 15 USD Separate test code from production code Remove redundant tests 5 USD + 10 EUR = 17 USD 1 USD + 1100 KRW = 2200 KRW# Determine exchange rate based on the currencies involved (from → to) Improve error handling when exchange rates are unspecified Improve the implementation of exchange rates Allow exchange rates to be modified
```

## Changing Exchange Rates

We'll start by modifying our existing test for conversion. We already know that conversion with a rate between two currencies (e.g., EUR→USD) works. We'll add to the test by adding a different rate for the same pair of currencies. We'll verify that subsequent conversions utilize this new exchange rate.

If  our  test  works  out  of  the  box,  we' d  have  blitzed  through  the green phase.  We'll address any necessary refactoring in the last phase.

## Go

Let's add a few more lines to the end of TestConversion .  We'll modify the  exchange  rate  to  1.3  and  validate  that  it  takes  effect.  We'll  also rename the test to reflect its intent. Here is the entire test:

```
func TestConversion(t *testing.T) {
    tenEuros := s.NewMoney(10, "EUR")
    actualConvertedMoney, err := bank.Convert(tenEuros, "USD")
    assertNil(t, err)
    assertEqual(t, s.NewMoney(12, "USD"), *actualConvertedMoney)
```

|



### Visual source notes



Go language marker, shown as the Go gopher.

<!-- PDF_PAGE: 189 -->

# PDF p. 189

```
    bank.AddExchangeRate("EUR", "USD", 1.3)
    actualConvertedMoney, err = bank.Convert(tenEuros, "USD")
    assertNil(t, err)
    assertEqual(t, s.NewMoney(13, "USD"), *actualConvertedMoney)
}
```

- This was previously the last line in the test.
- Updated exchange rate between the same two currencies.
- Reusing the same variables with = instead of := operator.
- Verifying that the conversion takes the updated rate into account. 4

Voilà! The test passes at first attempt.

By way of refactoring, we change the name of the test to better reflect its new intent: TestConversionWithDifferentRatesBetweenTwoCurrencies .

Out of curiosity: does the exchange rate between EUR and USD stay at 1.3 for tests that run after this test? That's easy to verify. Let's write a new test beneath TestConver sionWithDifferentRatesBetweenTwoCurrencies in  the money\_test.go file.  (Tests are run in the order they're specified in the source file.)

```
func TestWhatIsTheConversionRateFromEURToUSD(t *testing.T) {
    tenEuros := s.NewMoney(10, "EUR")
    actualConvertedMoney, err := bank.Convert(tenEuros, "USD")
    assertNil(t, err)
    assertEqual(t, s.NewMoney(12, "USD"), *actualConvertedMoney)
}
```

- Test name reflects its exploratory nature
- Body of  test  is  borrowed  from  the  first  half  of  the TestConversionWithDiffe rentRatesBetweenTwoCurrencies test

And the test fails with the unlucky number 13!

```
=== RUN   TestWhatIsTheConversionRateFromEURToUSD
    ... Expected {amount:12 currency:USD} Got {amount:13 currency:USD}
```

We needn't be superstitious: it turns out that the init() function runs once during the  test  run, not before  each  test  method.  Any  shared  state  modified  by  one  test  is visible to tests that run later. That is how we get $13.

|

<!-- PDF_PAGE: 190 -->

# PDF p. 190

Each init() function in a Go file runs once, in the order in which it' s specified.

It would be nice to keep our tests independent of each other: the behavior of one test leaching into another as a side effect isn't a good thing.

The problem is grounded in the interplay of these two facts:

1. The bank is shared among several tests.
2. There is no initialization of this shared state before each test.

We could solve the problem by altering either of these two facts. We could remove the shared bank or we  could  ensure  any  shared  state  is  properly  initialized  before  each test.

Keeping the shared bank is  useful: we can reference bank directly from any test that needs it. Let's move the initialization of the bank to happen before each test.

The simplest way to do this is to rename init to, say, initExchangeRates and explicitly call it from each test that needs bank with prepopulated exchange rates:

```
func initExchangeRates() {
        bank = s.NewBank()
        bank.AddExchangeRate("EUR", "USD", 1.2)
        bank.AddExchangeRate("USD", "KRW", 1100)
}
...
func TestAdditionOfDollarsAndWons(t *testing.T) {
        initExchangeRates()
...
}
```

- This is the old init method, now renamed. 0

2

- Explicit call to initExchangeRates in a test needs the bank struct.

3

- The rest of the test is the same.

With these changes, all tests pass.

Should we keep the exploratory test we wrote: TestWhatIsTheConversionRateFrom EURToUSD ? It doesn't test any new feature. What it did do is expose a certain brittleness  in  our  tests-a  brittleness  borne  of  unwarranted  and  unwanted  dependency between tests.

|

### Visual source notes



Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 191 -->

# PDF p. 191

What we really need is a mechanism to randomize the order in which tests are run so that  we  ferret  out  any  such  false  interdependencies  between  tests,  now  and  in  the future.

## Randomizing the Run Order of Our Go Tests

Go 1.17  introduced  the -shuffle flag,  which  allows  us  to  randomize  the  order  in which tests are executed. Here's how this flag can be used:

```
go test -v -shuffle on ./...
```

- Command to shuffle tests in a random order; the ... has to be typed literally 0

Try it a few times and see the test run-order change right before your eyes. The tests should all pass, regardless of order.



The -shuffle flag, added to the go test command in version 1.17 of Go, allows us to randomize the order in which tests are run. This helps unearth any accidental dependencies between tests.

With our curiosity sated, and knowing now there is a better way to discover accidental coupling between tests, we can delete the TestWhatIsTheConversionRateFromEUR ToUSD test. It has served its purpose.

Go's testing package  provides  other  mechanisms  for  setting  up  and  tearing  down the common state between tests. In particular, TableDrivenTests allows sophisticated strategies to organize your tests. A detailed discussion of such strategies, while interesting, is outside the scope of this book.

## JavaScript

We'll add a few more lines to the end of testConversion . We'll modify the exchange rate between EUR and USD to 1.3 and verify that this change takes effect. Here's the updated test method:

```
testConversion() { let tenEuros = new Money(10, "EUR"); assert.deepStrictEqual( this .bank.convert(tenEuros, "USD"), new Money(12, "USD")); this .bank.addExchangeRate("EUR", "USD", 1.3); assert.deepStrictEqual( this .bank.convert(tenEuros, "USD"), new Money(13, "USD")); }
```



|

### Original PDF monospaced lines

```text
testConversion() {
  let tenEuros = new Money(10, "EUR");
  assert.deepStrictEqual(this.bank.convert(tenEuros, "USD"),
    new Money(12, "USD"));
```

```text
    this.bank.addExchangeRate("EUR", "USD", 1.3);
    assert.deepStrictEqual(this.bank.convert(tenEuros, "USD"),
      new Money(13, "USD"));
  }
```

### Visual source notes



Preface’s green lizard icon identifying a practical tip. | JavaScript language marker, shown with the Node.js logo.

<!-- PDF_PAGE: 192 -->

# PDF p. 192

- This is the test we had before. 0
- Updated exchange rate between the same two currencies. 2
- Verifying that the conversion takes the updated rate into account. 3

And lo! The test passes as written.

We refactor the name of the test to better indicate its purpose: testConversionWith DifferentRatesBetweenTwoCurrencies .

There is a subtle side effect of our test, though. Because bank is a shared object among all the tests, the fact that we have changed the exchange rate is visible to all tests that run  subsequently.  We  can  verify  this  by  writing  a  test after testConversionWith DifferentRatesBetweenTwoCurrencies .  (Our  tests  are  discovered,  and  therefore run, in the order they're declared in the source file.)

```
  testWhatIsTheConversionRateFromEURToUSD() {
    let tenEuros = new Money(10, "EUR");
    assert.deepStrictEqual(this.bank.convert(tenEuros, "USD"),
      new Money(12, "USD"));
  }
```

- Test name reflects its exploratory nature
- Body of  test  is  borrowed  from  the  first  half  of  the testConversionWithDiffe rentRatesBetweenTwoCurrencies test

And the test duly fails with an assertion error:

```
Running: testWhatIsTheConversionRateFromEURToUSD() AssertionError [ERR_ASSERTION]: Expected values to be strictly deep-equal: + actual - expected Money { +   amount: 13, -   amount: 12, currency: 'USD' }
```

There are several ways to eliminate this undesirable side effect of one test on another. We could do any of the following:

1. Restore the EUR→USD exchange rate to the value set in the constructor at the end of the testConversionWithDifferentRatesBetweenTwoCurrencies .
2. Test-drive  a  new  feature  in  the Bank class  (namely, removeExchangeRate ),  and then use it at the end of testConversionWithDifferentRatesBetweenTwo Currencies .

|

### Original PDF monospaced lines

```text
Running: testWhatIsTheConversionRateFromEURToUSD()
AssertionError [ERR_ASSERTION]: Expected values to be strictly deep-equal:
+ actual - expected
```

```text
  Money {
+   amount: 13,
-   amount: 12,
    currency: 'USD'
  }
```

<!-- PDF_PAGE: 193 -->

# PDF p. 193

3. Use a new Bank() object  local  to testConversionWithDifferentRatesBetween TwoCurrencies so there are no side effects.
4. Test-drive a 'setUp / tearDown' feature in our test harness that allows us to create a new Bank() object before each test.
5. Use  a  different  exchange  rate  in testConversionWithDifferentRatesBetween TwoCurrencies that is not used by any other test.

We'll go with the penultimate option and create a setUp method.

We have a failing test, so we can write code to make it green. What's the shortest path to green? We can rename the constructor to setUp and call it manually before each test in our runAllTests method:

```
  setUp() {
    this.bank = new Bank();
    this.bank.addExchangeRate("EUR", "USD", 1.2);
    this.bank.addExchangeRate("USD", "KRW", 1100);
  }
...
  runAllTests() {
    let testMethods = this.getAllTestMethods();
    testMethods.forEach(m => {
      console.log("Running: %s()", m);
      let method = Reflect.get(this, m);
      try {
        this.setUp();
        Reflect.apply(method, this, []);
      } catch (e) {
        if (e instanceof assert.AssertionError) {
          console.log(e);
        } else {
          throw e;
        }
      }
    });
  }
```

- The constructor has been renamed as the setUp method.
- The existing runAllTests method. 2
- Call to the setUp method before each test method invocation. 3

That's all it takes: the test suite passes. We have enhanced our test harness to have a setUp method that's called before each test method. If needed, we can add a tearDown method in much the same way-although we'd drive it via a failing test, of course!

|

<!-- PDF_PAGE: 194 -->

# PDF p. 194

We can now delete the exploratory testWhatIsTheConversionRateFromEURToUSD -it has served its exploratory purpose.

## Randomizing the Run Order of Our JavaScript Tests

Interdependency between tests can come from multiple root causes. In our JavaScript tests, the shared Bank was one such cause. We have solved that problem through the setUp method.  But  how  can  we  be  sure  there  aren't  other  undesirable  side  effects from one test to another?

One technique that's often used to discover such side effects is to randomize the order of tests. How would we do that? We could use the Math.random() function to shuffle the test methods in our test harness. Here's a method that' d do that: 1

```
  randomizeTestOrder(testMethods) {
    for (let i = testMethods.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [testMethods[i], testMethods[j]] = [testMethods[j], testMethods[i]];
    }
    return testMethods;
  }
```

How would you use Table 6-2 in Chapter 6 to test drive the above method? Refer to the code for this chapter in the GitHub repository to see the results.

## Python

We start by adding a few lines to the end of testConversion .  We'll vary the exchange rate between EUR and USD to 1.3 and assert that this new rate is used for a second conversion between the two currencies. Here's the test method in its entirety:

2



```
def testConversion(self): tenEuros = Money(10, "EUR") self.assertEqual(self.bank.convert(tenEuros, "USD"), Money(12, "USD")) self.bank.addExchangeRate("EUR", "USD", 1.3) self.assertEqual(self.bank.convert(tenEuros, "USD"), Money(13, "USD"))
```

- This is the test we had before.
- Updated exchange rate between the same two currencies.

1 Inspired by the code at w3docs.

|

### Original PDF monospaced lines

```text
def testConversion(self):
      tenEuros = Money(10, "EUR")
      self.assertEqual(self.bank.convert(tenEuros, "USD"), Money(12, "USD"))
```

```text
self.bank.addExchangeRate("EUR", "USD", 1.3)
self.assertEqual(self.bank.convert(tenEuros, "USD"), Money(13, "USD"))
```

### Visual source notes



Python language marker, shown with the Python logo.

<!-- PDF_PAGE: 195 -->

# PDF p. 195

Verifying that the conversion takes the updated rate into account. 3

Success! The test passes at first attempt.

We rename the test to testConversionWithDifferentRatesBetweenTwoCurrencies . This captures the new intent of the test more fully.

Out of  curiosity,  is  the  updated  EUR→USD  exchange  rate  in testConversionWith DifferentRatesBetweenTwoCurrencies visible to other tests? To verify this, we can write a test whose name causes it to run after all other tests.



By default, tests in Python are run in the order of their alphabetically sorted test method names.

```
def testWhatIsTheConversionRateFromEURToUSD(self):
    tenEuros = Money(10, "EUR")
    self.assertEqual(self.bank.convert(tenEuros, "USD"), Money(12, "USD"))
```

Test name reflects its exploratory nature

0

2

Body of this  test  is  borrowed  from  the  first  half  of testConversionWithDiffe rentRatesBetweenTwoCurrencies test

And this test also passes. Excellent! Python's test framework ensures that there are no side  effects  from  one  test  to  another,  because  the setUp method is run before each test.



Using Python's unittest package, subclassing the TestCase class, and  overriding  the setUp method  promotes  test  isolation.  The setUp method runs before each test, ensuring common objects are created afresh.

火

With our curiosity about test independence quelled, we delete testWhatIsTheConver sionRateFromEURToUSD -it has served its short-lived purpose.

With this fast lap around the RGR cycle, we're done with this feature.

### Visual source notes



Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 196 -->

# PDF p. 196

## Randomizing the Run Order of Our Python Tests

When we run our Python tests with python3 test\_money.py , the tests run in alphabetical order by name. Could we randomize the order in which these tests are run, to expose any other nefarious interdependencies lurking between the tests?

The pytest-random-order plugin for the pytest-testing framework allows us to do just that. We haven't used any testing frameworks thus far in this book. Appendix B does introduce PyTest, which is compatible with the Python tests we've written.

Using  Pytest  with  the  pytest-random-order  plugin,  we  could  easily  randomize  our tests by running this command:

pytest -v --random-order

Running our Python tests using pytest-random-order plugin

This would run the tests in-you guessed it-a random order. The precise order will vary from one run to the next-thereby increasing the likelihood that any side effects between tests are laid bare through failures.

## Committing Our Changes

We added tests to showcase an existing feature. Let's highlight this in our Git commit message:



git add . git commit -m "test: verified behavior when modifying an existing exchange rate"

## Where We Are

In this chapter, we added tests to document an existing feature and learned about test independence. We looked at ways to randomize the order in which tests are run, to expose any unintentional side effects. This makes our entire test suite more robust.



Tests-especially unit tests-should be independent of each other. One test should not rely on the success, failure, or even side effects caused by another test.

We're done with all the features on our list.

### Original PDF monospaced lines

```text
git add .
git commit -m "test: verified behavior when modifying an existing exchange rate"
```

### Visual source notes



Preface’s orange insect icon identifying important information. | Git logo marks a source-control step in the example.

<!-- PDF_PAGE: 197 -->

# PDF p. 197

There remains one significant aspect that our code would benefit from. It's not a feature that would be present in production code, such as we've added in several preceding chapters. It's not even a test that would give us more confidence, like the one we carried out in this chapter. It's something that would add value by continuously validating our code.



The  code  for  this  chapter  is  in  a  branch  named  'chap12'  in  the GitHub repository.

### Visual source notes



Preface’s green lizard icon identifying a practical tip.

<!-- PDF_PAGE: 198 -->

# PDF p. 198

<!-- Visually blank or decorative page; see the original PDF. -->
