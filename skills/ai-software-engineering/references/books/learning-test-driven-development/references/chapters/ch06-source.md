# Modules in JavaScript

<!-- PDF_PAGE: 105 -->

# PDF p. 105

## Modules in JavaScript

A module is a function or object that presents an interface but that hides its state and implementation.

```
-Douglas Crockford, JavaScript: The Good Parts (O'Reilly, 2008)
```

In  this  chapter,  we'll  take  several  actions  that  clean  up  and  improve  our  JavaScript code. We'll separate our test code from our production code using JavaScript modules. There are several ways to write modules in JavaScript-we'll look at four different styles and their applicability to our code. We'll turn our attention to how our test code is organized, then improve how it runs and the output it produces. Finally, we'll remove some redundancy in our tests. That's a lot of work, so let's get to it!

## Separating Our Code into Modules

Let's separate the Money and Portfolio classes from the test code. We create two new files  named money.js and portfolio.js in  the  same  folder  as test\_money.js and move the relevant code there. Here's our new folder structure:

```
js
├── money.js
├── portfolio.js
└── test_money.js
```

This is how portfolio.js looks:

```
class Portfolio { constructor() { this .moneys = []; } add(...moneys) { this .moneys = this .moneys.concat(moneys);
```

### Original PDF monospaced lines

```text
class Portfolio {
    constructor() {
        this.moneys = [];
    }
```

```text
add(...moneys) {
    this.moneys = this.moneys.concat(moneys);
```

<!-- PDF_PAGE: 106 -->

# PDF p. 106

```
} evaluate(currency) { let total = this .moneys.reduce((sum, money) => { return sum + money.amount; }, 0); return new Money(total, currency); } }
```

The file money.js ,  not shown here, similarly contains the Money class and its methods.

When  we  now  run  our  tests  by  executing node  js/test\_money.js from  the TDD\_Project\_Root folder, we get our old friend, ReferenceError :

```
ReferenceError: Money is not defined
```

Now that the classes Money and Portfolio are in their own files, they are no longer accessible from the test code. What to do?

We take a hint from our test code: we use the require statement to access the assert library. Can we require both Money and Portfolio ?

Yes, we can! However, before we do that, we first have to export those classes from their respective files.

At the very end of money.js , let' s add a line to export the Money class:

```
module.exports = Money; Similarly, we add a module.exports statement at the end of portfolio.js file: module.exports = Portfolio; Now, at the top of test_money.js , let' s add two require statements: const Money = require('./money'); const Portfolio = require('./portfolio'); What happens when we run our tests now? We get the ReferenceError again: .../portfolio.js:14 return new Money(total, currency); ^
```

```
ReferenceError: Money is not defined
```

Wait: the error is now being reported in the portfolio.js file. Of course! Portfolio depends on Money , so we need to specify this dependency at the top of portfolio.js file, too:

```
const Money = require('./money');
```

|

### Original PDF monospaced lines

```text
    evaluate(currency) {
        let total = this.moneys.reduce((sum, money) => {
            return sum + money.amount;
        }, 0);
        return new Money(total, currency);
    }
}
```

```text
const Money = require('./money');
const Portfolio = require('./portfolio');
```

```text
.../portfolio.js:14
        return new Money(total, currency);
        ^
```

<!-- PDF_PAGE: 107 -->

# PDF p. 107

After all these changes, our tests are passing again. Yay!

Separating  our  code  into module s  makes  the  dependency  tree  of  our  code  clearer. Figure 6-1 shows the dependencies.

Figure 6-1. The dependency diagram of our JavaScript code after separating it into three source files



## A Segue into JavaScript Modules

Modules-components  of  code  packaged  as  a  unit  to  promote  reuse-are  a  wellunderstood  concept  in  many  programming  languages.  JavaScript  is  no  different. Except,  perhaps,  in  having  multiple  ways  in  which  modules  can  be  specified  and (re)used.

ES5 and earlier editions of ECMAScript did not define modules. However, the need to  modularize  code  was  very  pressing  and  very  real;  therefore,  different  flavors  of modules emerged over time.

## CommonJS

CommonJS is the style favored by Node.js. It's also the style used in the JavaScript code shown in this chapter.

CommonJS uses a module.exports statement in each source file (i.e., module) containing an object-which could be a class, a function, or a constant-that other modules need. Those other modules then have a require statement before they can use that dependent object. Although the require statement can be put anywhere before the  first  use  of  the  dependency,  it's  customary  to  put  all require statements  in  a group at the top of the file.

### Visual source notes

JavaScript test_money.js depends on Money and Portfolio in stocks and on assert from library code; Portfolio uses Money.

[Original PDF p. 107 — asset-30-p0107 no Drive](https://drive.google.com/file/d/14ALONEDA2qQ9LNYjUVOOg_ljgteYx1P_/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-30-p0107.png`

<!-- PDF_PAGE: 108 -->

# PDF p. 108

## Asynchronous Module Definition (AMD)

The asynchronous module definition (AMD) specification, as its name implies, facilitates  the  asynchronous  loading  of  multiple  modules.  This  means  modules  can  be loaded separately (and many at a time, if possible) instead of sequentially (one after the other). This asynchronous loading is highly desirable when JavaScript code runs in a web browser, as it can noticeably improve the responsiveness of web pages and websites. This is shown in Figure 6-2.

Figure 6-2. Asynchronous module definition allows modules to be loaded separately and concurrently (image from Wikipedia.org, courtesy Ле Лой)



AMD is not supported out of the box by Node.js. A couple of popular implementations  of  AMD  are  RequireJS  and  Dojo  Toolkit.  RequireJS  is  available  as  a  Node.js package, whereas Dojo Toolkit can be installed via Bower, which is yet another package management system (similar to Node.js).

From the previous paragraph, it may appear that grafting AMD on top of a Node.js app is a bit of work. That is because of a couple of fundamental decisions that the designers of Node.js and AMD have taken about the respective styles:

Server-side module management: optimized for correctness

Node.js, whose runtime is designed for building server-side apps outside the confines of a web browser, 1 strongly favors the CommonJS style of defining module dependencies.  CommonJS  ensures  deterministic  loading  of  modules,  which means that modules may wait on other modules to load. This is best illustrated by  the  way  Node.js's  CommonJS  implementation  ensures  that  even  cyclical dependencies-which  are,  in  general,  a  bad  choice-are  resolved  predictably. This waiting is less of a concern on the server, because there are other mechanisms  to  improve  application  performance  (e.g.,  statelessness  and  horizontal scaling).

1 The 'Hello World' example on Node.js is an HTTP server, betraying its preference for backend apps.

### Visual source notes

Asynchronous module definition: independent modules can be loaded in parallel instead of waiting for a fixed serial loading order.

[Original PDF p. 108 — asset-31-p0108 no Drive](https://drive.google.com/file/d/1Q82cDsYxNOgs_5g5b2jHoIqMbhNvmp4L/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-31-p0108.png`

<!-- PDF_PAGE: 109 -->

# PDF p. 109

The AMD style, which is optimized for use in browsers, is built around the idea of asynchronous loading-it's right there in the name! Loading modules as fast as possible is vital in JavaScript code that runs in a web browser, because any latency due to slow loading is painfully obvious to the human user.

Because of the contrasting needs of running JavaScript on a server versus running it inside a web browser, the two module-definition styles-CommonJS and AMD-are optimized in different ways.

This  book  does  not  show  the  AMD  style  of  module  management  because  its  JavaScript code is of a client-side flavor-it's intended to be run inside a web browser.

## Universal Module Definition (UMD)

Universal module definition (UMD) is a design pattern and not an official specification. Think of it as a societal convention (like shaking hands with the right hand) and not a law (like driving on the left side of the road in Ireland). The pattern consists of two  parts:  an  immediately  invoked  function  expression  (IIFE)  and  an  anonymous function  that  creates  a  module.  A  robust  implementation  of  this  design  pattern accounts for different libraries (such as AMD or CommonJS) and exports the function  accordingly.  Implementing  AMD with such fallback features  usually  results  in more lines of code. The code snippet below shows how to use UMD to export and import the Money class: 2

```
// ------------------------------------
// money.js (entire file)
// ------------------------------------
(function (root, factory) {
    if (typeof define === "function" && define.amd) {
        define("Money", [], factory);
    } else {
        root.Money = factory();
    }
}(this, function () {
    class Money {
        constructor(amount, currency) {
            this.amount = amount
            this.currency = currency
        }
        times(multiplier) {
            return new Money(this.amount * multiplier, this.currency)
        }
        divide(divisor) {
            return new Money(this.amount / divisor, this.currency)
```

2 This UMD pattern is inspired by this code sample.

|

<!-- PDF_PAGE: 110 -->

# PDF p. 110

```
} }; return Money; })); // ------------------------------------// test_money.js (one example usage) // ------------------------------------const m = require('./money'); let fiveDollars = new m.Money(5, "USD");
```

Because of the relative verbosity of the UMD pattern, this book eschews its use.

## ESModules

As the name implies, ESModules is the standard promoted by ECMAScript. It is syntactically similar to CommonJS with a few differences. There is an export keyword, which can be used to export anything-e.g., a class , var , or function -from a module. Instead of require ,  an import statement allows a dependent module to import and use another module that it needs.

Node.js  has  supported  ESModules  for  a  few  versions.  Versions  v14  and  v16,  referenced in this book, support it fully. To use ESModules instead of the default CommonJS, we need to do the following steps:

1. Either rename  our  source  files  to  end  in .mjs instead of .js or add  a package.json file with { "type": "module" } in our source folder.
2. Declare and export modules using directives like export class Money .
3. Import modules using directives like import {Money} from './money.mjs'; .

This  code  snippet  shows  how  to  use  ESModules.  It  shows  the  files  as  renamed  to end  with .mjs (which  is  simpler  because  it  does  not  require  the  creation  of  a package.json file):

```
// ------------------------------------// portfolio.mjs (entire file) // ------------------------------------import {Money} from './money.mjs'; export class Portfolio { constructor() { this .moneys = []; } add() { this .moneys = this .moneys.concat(Array.prototype.slice.call(arguments)); }
```

|

### Original PDF monospaced lines

```text
        }
    };
```

```text
    return Money;
}));
```

```text
// ------------------------------------
// test_money.js (one example usage)
// ------------------------------------
const m = require('./money');
let fiveDollars = new m.Money(5, "USD");
```

```text
// ------------------------------------
// portfolio.mjs (entire file)
// ------------------------------------
import {Money} from './money.mjs';
```

```text
export class Portfolio {
    constructor() {
        this.moneys = [];
    }
    add() {
        this.moneys = this.moneys.concat(Array.prototype.slice.call(arguments));
    }
```

<!-- PDF_PAGE: 111 -->

# PDF p. 111

```
evaluate(currency) { let total = this .moneys.reduce( (sum, money) => { return sum + money.amount; }, 0); return new Money(total, currency); } } // ------------------------------------// test_money.mjs (example usage only) // ------------------------------------import * as assert from 'assert'; import {Money} from './money.mjs'; import {Portfolio} from './portfolio.mjs'; let fifteenDollars = new Money(15, "USD"); let portfolio = new Portfolio(); portfolio.add(fiveDollars, tenDollars); assert.deepStrictEqual(portfolio.evaluate("USD"), fifteenDollars);
```

## Improving Our Tests

The most obvious problem plaguing our tests is that they have a loose, almost accidental structure. There is no organization in test functions, no encapsulation of data used by each test. We have one JavaScript file with almost two dozen statements, four of which happen to be calls to assert methods. That's about it.

Another smaller problem is that we have two tests for multiplication, and one each for division and addition. The two tests for multiplication test the same feature, albeit with different currencies.

JavaScript has several test libraries and frameworks. Appendix B describes a few of them. As stated in Chapter 0, we shun all of these, settling on using the assert package within Node. Without the structure enforced by a library or framework, how can we add structure to our code to make it modular?

In particular, we' d like the items listed in Table 6-1.

Table 6-1. List of improvements to our tests

|   Item | Description                                                                                                                 |
|--------|-----------------------------------------------------------------------------------------------------------------------------|
|      1 | Remove one of the two multiplication tests.                                                                                 |
|      2 | Organize tests in a class comprising test methods with names that reflect the intent of each test.                          |
|      3 | Allow us to run all the test methods automatically, including any future tests we write.                                    |
|      4 | Produce succinct output when tests run successfully (while preserving the verbose messages we already get when tests fail). |
|      5 | Run all subsequent tests even if an earlier one fails with an AssertionError .                                              |

|

### Original PDF monospaced lines

```text
    evaluate(currency) {
        let total = this.moneys.reduce( (sum, money) => {
            return sum + money.amount;
          }, 0);
        return new Money(total, currency);
    }
}
```

```text
// ------------------------------------
// test_money.mjs (example usage only)
// ------------------------------------
import * as assert from 'assert';
import {Money} from './money.mjs';
import {Portfolio} from './portfolio.mjs';
```

```text
let fifteenDollars = new Money(15, "USD");
let portfolio = new Portfolio();
portfolio.add(fiveDollars, tenDollars);
assert.deepStrictEqual(portfolio.evaluate("USD"), fifteenDollars);
```

<!-- PDF_PAGE: 112 -->

# PDF p. 112

Let's take a brief sojourn to make these improvements to our test code. What's more, we'll use TDD to accomplish the aforementioned goals. (That should come as no surprise, since we're roughly halfway into a book on TDD!)

## Removing Redundancy in Tests

Let's first delete the line of code that asserts multiplication in dollars, taking care to not delete the variables named fiveDollars and tenDollars , which we need for our Portfolio test. Let's move these variables closer to that test. We now have three tests, segmented out by empty lines:

```
const assert = require('assert'); const Money = require('./money'); const Portfolio = require('./portfolio'); let tenEuros = new Money(10, "EUR"); let twentyEuros = new Money(20, "EUR"); assert.deepStrictEqual(tenEuros.times(2), twentyEuros); let originalMoney = new Money(4002, "KRW"); let actualMoneyAfterDivision = originalMoney.divide(4); let expectedMoneyAfterDivision = new Money(1000.5, "KRW"); assert.deepStrictEqual(actualMoneyAfterDivision, expectedMoneyAfterDivision); let fiveDollars = new Money(5, "USD"); let tenDollars = new Money(10, "USD"); let fifteenDollars = new Money(15, "USD"); let portfolio = new Portfolio(); portfolio.add(fiveDollars, tenDollars); assert.deepStrictEqual(portfolio.evaluate("USD"), fifteenDollars);
```

This is a good starting point for adding some structure.

## Adding a Test Class and Test Methods

How should we make changes to our test code, using the principles  of  test-driven development?

We have one thing going for us: we have green tests right now. We can refactor either our  production  code  or  our  test  code  using  TDD  as  long  as  we  run  our  tests  frequently. The current behavior of tests is that if we don't get any output, it could indicate one of these scenarios:

- All tests ran successfully.

or

- One or more broken tests didn't run.

|

### Original PDF monospaced lines

```text
const assert = require('assert');
const Money = require('./money');
const Portfolio = require('./portfolio');
```

```text
let tenEuros = new Money(10, "EUR");
let twentyEuros = new Money(20, "EUR");
assert.deepStrictEqual(tenEuros.times(2), twentyEuros);
```

```text
let originalMoney = new Money(4002, "KRW");
let actualMoneyAfterDivision = originalMoney.divide(4);
let expectedMoneyAfterDivision = new Money(1000.5, "KRW");
assert.deepStrictEqual(actualMoneyAfterDivision, expectedMoneyAfterDivision);
```

```text
let fiveDollars = new Money(5, "USD");
let tenDollars = new Money(10, "USD");
let fifteenDollars = new Money(15, "USD");
let portfolio = new Portfolio();
portfolio.add(fiveDollars, tenDollars);
assert.deepStrictEqual(portfolio.evaluate("USD"), fifteenDollars);
```

<!-- PDF_PAGE: 113 -->

# PDF p. 113

That's why item 3 in Table 6-1 is important.

Since silence ≠ success, we'll adopt a TDD strategy tailored to our situation, as shown in Table 6-2.

Table 6-2. Modified RGR strategy to improve the behavior of our tests

|   Step | Description                                                                                                                                                                                                | RGR phase   |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
|      1 | Run our tests first before we make any changes, verifying that all tests pass.                                                                                                                             | GREEN       |
|      2 | Improve our test code, with a preference for keeping all changes small. Run our tests again , observing if there are any failures.                                                                         | REFACTOR    |
|      3 | If there are no failures, we deliberately break our tests one at a time by modifying the assert statements. We'll run the tests a third time to verify that the expected error messages are in the output. | RED         |
|      4 | When we are satisfied that the tests indeed produce output when broken, we revert the deliberately induced errors. This ensures the tests pass again. We're ready to recommence the RGR cycle.             | GREEN       |

Notice that the three phases of RGR still occur, and in the same order. The only difference is that, because our tests are currently silent when they pass, we will deliberately break them in the red phase to ensure that we're making progress.

Does the third step, where we deliberately break the tests, seem odd? It's appropriate to remember the purpose of tests, so aptly captured by Dijkstra in Software Engineering Techniques :

Testing shows the presence, not the absence of bugs.

Temporarily changing production code to deliberately break a unit test is a nifty trick. It reassures us that the test is reliably run as part of the suite and that it indeed executes the particular line(s) of production code. Remember to revert the code so the test returns to green!

We'll repeat the steps listed in Table 6-2 until we accomplish all remaining items in Table 6-1.

Let's add a class named MoneyTest in test\_money.js . Let's also move the three code blocks  into  three  methods  named testMultiplication , testDivision ,  and test Addition respectively. Here's how our newly minted class looks:

```
const assert = require('assert'); const Money = require('./money'); const Portfolio = require('./portfolio'); class MoneyTest { testMultiplication() { let tenEuros = new Money(10, "EUR"); let twentyEuros = new Money(20, "EUR"); assert.deepStrictEqual(tenEuros.times(2), twentyEuros);
```

|

### Original PDF monospaced lines

```text
const assert = require('assert');
const Money = require('./money');
const Portfolio = require('./portfolio');
```

```text
class MoneyTest {
  testMultiplication() {
    let tenEuros = new Money(10, "EUR");
    let twentyEuros = new Money(20, "EUR");
    assert.deepStrictEqual(tenEuros.times(2), twentyEuros);
```

<!-- PDF_PAGE: 114 -->

# PDF p. 114

```
} testDivision() { let originalMoney = new Money(4002, "KRW") let expectedMoneyAfterDivision = new Money(1000.5, "KRW") assert.deepStrictEqual(originalMoney.divide(4), expectedMoneyAfterDivision) } testAddition() { let fiveDollars = new Money(5, "USD"); let tenDollars = new Money(10, "USD"); let fifteenDollars = new Money(15, "USD"); let portfolio = new Portfolio(); portfolio.add(fiveDollars, tenDollars); assert.deepStrictEqual(portfolio.evaluate("USD"), fifteenDollars); } }
```

This runs so silently that we wonder if it's running at all! Let's follow the modified RGR cycle described in Table 6-2 and break one of the assertions deliberately. In test Multiplication , we change the 2 to 2000 :

```
assert.deepStrictEqual(tenEuros.times(2000), twentyEuros);
```

There is still no output. This proves that we're not running any of the tests. Let's add a runAllTests() method to the class and call it outside the class:

```
class MoneyTest { testMultiplication() { ... } testDivision() { ... } testAddition() { ... } runAllTests() { this this .testDivision(); this .testAddition(); } } new
```

```
.testMultiplication(); MoneyTest().runAllTests(); Now we get the expected error from our deliberately broken test: code: 'ERR_ASSERTION', actual: Money { amount: 20000, currency: 'EUR' }, expected: Money { amount: 20, currency: 'EUR' },
```

|

### Original PDF monospaced lines

```text
  }
  testDivision() {
    let originalMoney = new Money(4002, "KRW")
    let expectedMoneyAfterDivision = new Money(1000.5, "KRW")
    assert.deepStrictEqual(originalMoney.divide(4), expectedMoneyAfterDivision)
  }
```

```text
  testAddition() {
    let fiveDollars = new Money(5, "USD");
    let tenDollars = new Money(10, "USD");
    let fifteenDollars = new Money(15, "USD");
    let portfolio = new Portfolio();
    portfolio.add(fiveDollars, tenDollars);
    assert.deepStrictEqual(portfolio.evaluate("USD"), fifteenDollars);
  }
}
```

```text
class MoneyTest {
  testMultiplication() {
...
  }
  testDivision() {
...
  }
```

```text
  testAddition() {
...
  }
```

```text
  runAllTests() {
    this.testMultiplication();
    this.testDivision();
    this.testAddition();
  }
}
```

```text
new MoneyTest().runAllTests();
```

```text
code: 'ERR_ASSERTION',
actual: Money { amount: 20000, currency: 'EUR' },
expected: Money { amount: 20, currency: 'EUR' },
```

<!-- PDF_PAGE: 115 -->

# PDF p. 115

Let's revert the deliberately broken test back to its correct form.

When we run our class now, the tests run. We've accomplished item 2 in Table 6-1.

## Discovering and Running Tests Automatically

We'd like to create a mechanism whereby we can automatically discover all the tests and then run them. This can be broken down into two parts:

1. Discover the names of all the test methods in our class (i.e., methods that start with test because that's our naming convention).
2. Execute these methods one by one.

Let's tackle part 2 first. If we had the names of all our test methods in an array, we could use the Reflect object in standard library to execute them.



The Reflect object in ES6 provides Reflection capabilities. It allows us to write code that can inspect, execute, and even modify itself.

Let's add a new method to MoneyTest that simply returns an array of strings, where each string is the name of one of our test methods:

```
  getAllTestMethods() {
    let testMethods = ['testMultiplication', 'testDivision', 'testAddition'];
    return testMethods;
  }
```

Yes, this is not 'discovering the names of all the test methods' that we said in part 1! We'll get to this shortly.

We can now call Reflect.get and Reflect.apply in runAllTests to  call  our  test methods in succession:

```
  runAllTests() {
    let testMethods = this.getAllTestMethods();
    testMethods.forEach(m => {
      let method = Reflect.get(this, m);
      Reflect.apply(method, this, []);
    });
  }
```

- Get names of all test methods.
- Get the method object for each test method name via reflection.

|

### Visual source notes



Preface’s green lizard icon identifying a practical tip.

<!-- PDF_PAGE: 116 -->

# PDF p. 116

Invoke the test method with no arguments on this object.

We first call the getAllTestsMethods to get the test method names. For each name, we get the method object  by  calling Reflect.get .  We invoke this method by  calling Reflect.apply . The second parameter to Reflect.apply is the object on which the method is  invoked,  which  is this instance  of TestMoney .  The  last  parameter  to Reflect.apply is  an  array of any parameters required to invoke method -which, in our  case,  is  always  an  empty  array  because  none  of  our  tests  methods  require  any parameters.

When we run our  tests  now,  they  still  run.  Deliberately  breaking  the  tests  one  by one-pursuant  to  the  strategy  described  in  Table  6-2-yields  the  expected  error messages.

Turning our attention to part 1: we're executing our  tests  methods  using  reflection, but  we're  not  fi nding their  names  automatically.  Let's  improve  our getAllTest Methods method to discover all methods whose names start with test :

```
  getAllTestMethods() {
    let moneyPrototype = MoneyTest.prototype;
    let allProps = Object.getOwnPropertyNames(moneyPrototype);
    let testMethods = allProps.filter(p => {
      return typeof moneyPrototype[p] === 'function' && p.startsWith("test");
    });
    return testMethods;
  }
```

- Get the prototype for this MoneyTest object. 0
- Get all the properties defined on the MoneyTest prototype (but not any inherited ones). 2
- Retain only those functions whose names start with test , filtering out all the rest.



The Object.getOwnPropertyNames method returns an array of all properties-including methods-found directly in a given object. It does not return inherited properties.

We call the Object.getOwnPropertyNames to get all the properties defined for Money Test.prototype .  Why the prototype and not simply MoneyTest ?  It  is  because JavaScript (as well as ES6) has prototype-based inheritance , not class-based inheritance as in  many  other  languages.  The  methods  declared  within  the MoneyTest class  are  in reality attached to the object reachable via the prototype property of MoneyTest .

|

### Visual source notes



Preface’s green lizard icon identifying a practical tip.

<!-- PDF_PAGE: 117 -->

# PDF p. 117

火



Next, we iterate over all the properties of MoneyTest and select all (and only) those that  are  of  type function and  start  with test .  Because  of  our  naming  convention, these are our test methods. We return this array of test method names.

Running our tests validates that all of them are indeed still executing. We verify this by deliberately breaking each of them and observing the assertion failures that show up. That's the top three items in Table 6-1 accomplished.

## Produce Output When Tests Run Successfully

Throughout this section, as we worked through the items described in Table 6-1, we had to deliberately break our tests to verify that they were still running as we made changes to test\_money.js . This is the modified RGR cycle described in Table 6-2. It would be really  nice  if  we  got  a  brief  output  upon  success,  instead  of  the  absolute silence we currently have when the tests are green. (There is a 'Soylent Green' joke in there somewhere!)

Let's  add  a  simple  output  line  to  the runAllTests method  that  prints  the  name  of each test before executing it:

```
    runAllTests() {
        let testMethods = this.getAllTestMethods();
        testMethods.forEach(m => {
            console.log("Running: %s()", m);
            let method = Reflect.get(this, m);
            Reflect.apply(method, this, []);
        });
    }
```

Print the name of the method before invoking it. 0

Now, when we run our tests, we get a short and meaningful message even when tests are green:

```
Running: testMultiplication()
Running: testDivision()
Running: testAddition()
```

|

### Visual source notes



Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 118 -->

# PDF p. 118

## Run All Tests Even When an Earlier Test Assertion Fails

As we were following the modified RGR cycle described in Table 6-2, we noticed that when we deliberately break a test that runs first (e.g., TestMultiplication ), the subsequent tests don't run at all. This can be misleading because the first failing test may not be the only failing test. When test-driving code, it's vital to be aware of the broad impact of any change, not a myopic perspective that gets us fixated on the first problem that shows up.

We'd like our test class to run all the tests, even when one or more of them fail.

The reason the first assertion failure stops the test execution is that we're not handling the AssertionError s that are thrown. We could catch AssertionError s and log them to  the  console.  Let's  add  a try ... catch block  around the Reflect.apply call  in our runAllTests method to do just that:

```
  runAllTests() {
    let testMethods = this.getAllTestMethods();
    testMethods.forEach(m => {
      console.log("Running: %s()", m);
      let method = Reflect.get(this, m);
      try {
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

- Surround the method invocation in a try ... catch block. 0





Log only AssertionError s. 2



Rethrow all other errors.

We catch all  errors.  However,  we  only  output AssertionError s  to  the  console;  we rethrow the rest. (We do not want to inadvertently interfere with other errors, such as the TypeError s and ReferenceError s we've already seen.)

After this change, all our tests run every time we run MoneyTest . For example, when we deliberately break testMultiplication , the other teststestDivision and test Addition -run successfully after the assertion error.

<!-- PDF_PAGE: 119 -->

# PDF p. 119

```
Running: testMultiplication() AssertionError [ERR_ASSERTION]: Expected values to be strictly deep-equal: + actual - expected Money { +   amount: 20, -   amount: 2000, currency: 'EUR' } ... Running: testDivision() Running: testAddition()
```

Sweet! We've accomplished all the items in Table 6-1.

## Committing Our Changes

We have added new files and redistributed code among them. This is a particularly good time to commit our changes to our local Git repository:

D



```
git add . git commit -m "refactor: created Money and Portfolio modules; improved tests" The output should validate our changes: [main 5781251] refactor: created Money and Portfolio modules; improved tests 3 files changed, 84 insertions(+), 50 deletions(-) create mode 100644 js/money.js create mode 100644 js/portfolio.js rewrite js/test_money.js (95%)
```

- The 95% is the similarity index: the percentage of the file that's unchanged. 0

## Where We Are

In this chapter, we separated our code by creating modules for Money and Portfolio . The separation allowed us to explicitly specify our dependencies and to ensure there are no dependencies from production code to test code.

Of the several module definition styles and standards available in JavaScript, we chose the  CommonJS  style-which  is  the  default  for  NodeJS  apps.  Going  forward,  we'll keep this style of module definition for the remainder of this book.

We also saw how to adopt the UMD and ESModules styles in our code.

We improved the organization of our tests by introducing a test class, test methods, and a mechanism to run all tests automatically. The tests now produce output when they pass (succinctly) and when they fail (verbosely). We also ensured that all tests

|

### Original PDF monospaced lines

```text
Running: testMultiplication()
AssertionError [ERR_ASSERTION]: Expected values to be strictly deep-equal:
+ actual - expected
```

```text
  Money {
+   amount: 20,
-   amount: 2000,
    currency: 'EUR'
  }
...
Running: testDivision()
Running: testAddition()
```

```text
git add .
git commit -m "refactor: created Money and Portfolio modules; improved tests"
```

```text
[main 5781251] refactor: created Money and Portfolio modules; improved tests
 3 files changed, 84 insertions(+), 50 deletions(-)
 create mode 100644 js/money.js
 create mode 100644 js/portfolio.js
 rewrite js/test_money.js (95%)
```

### Visual source notes



Git logo marks a source-control step in the example.

<!-- PDF_PAGE: 120 -->

# PDF p. 120

run even when some of them fail early due to assertion errors. Finally, we cleansed our code by removing a redundant multiplication test.



The  code  for  this  chapter  is  in  a  branch  named  'chap06'  in  the GitHub repository.

### Visual source notes



Preface’s green lizard icon identifying a practical tip.
