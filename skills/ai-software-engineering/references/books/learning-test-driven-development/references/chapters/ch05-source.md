# Packages and Modules in Go

<!-- PDF_PAGE: 95 -->

# PDF p. 95

## CHAPTER 5

## Packages and Modules in Go

Go programs are constructed by linking together packages. A Go package in turn is constructed from one or more source files...

[-The Go Programming Language Specification](https://oreil.ly/YWhHE)

In this chapter, we'll do a few things that clean up our Go code. We'll look at the Go module we created back in Chapter 0 and see its purpose in separating code. Then we'll do the work to separate our test code from our production code using packages. Finally, we'll remove some redundancy from our code, making things compact and meaningful.

## Separating Our Code into Packages

Let's  begin  by  separating  our  test  code  from  our  production  code.  This  entails  two separate tasks:

1. Separating test code from production code.
2. Ensuring the dependency is only from the test code to the production code.

We have production code for Money and Portfolio sitting  next  to  our  test  code  in one file-money\_test.go . Let's first create two new files named money.go and portfo lio.go . We'll put both these files in the $TDD\_PROJECT\_ROOT/go folder. Next, we move code for the relevant classes, Money and Portfolio , to their appropriate files. This is how portfolio.go looks:

```
package main type Portfolio []Money
```

<!-- PDF_PAGE: 96 -->

# PDF p. 96

```
func (p Portfolio) Add(money Money) Portfolio { p = append(p, money) return p } func (p Portfolio) Evaluate(currency string ) Money { total := 0.0 for _, m := range p { total = total + m.amount } return Money{amount: total, currency: currency} }
```

The  file money.go ,  not  shown  here,  similarly  contains  the Money  struct and  its methods.

If we run our tests now, they're all green. Yay! Because everything is in the main package, we didn't have to do anything special to access Portfolio and Money code from our tests. In particular, we don't have to add any import statements to our test class, like the one we have to import the testing module.

We have  separated  the  source  code  into  separate  fi les ,  but  what  about  higher-level organization of code? We'd like to group Portfolio and Money together in a namespace  to  indicate  they  both  pertain  to  the  'stock'  market-another  term  borrowed from our domain.

Before we do this separation, let's take a look at how modules and packages work in Go.

## Go Modules

A Go program typically consists of multiple source files. Each Go source file declares the package to which it belongs. That declaration is in the very first line of code in the file. For all three of our source files, the declaration is package main , specifying that all our code currently resides in the main package.

In general, a Go code repository comprises exactly one module. This module includes multiple packages, which in turn contain several files each.



Module support is a fast-evolving feature and a topic of great interest in Go. This book uses module mode ,  which is the default (and favored) style in Go v1.13 onward. The older style, using GOPATH , is largely incompatible with Go modules. GOPATH -style is not used in this book.

|

### Original PDF monospaced lines

```text
func (p Portfolio) Add(money Money) Portfolio {
    p = append(p, money)
    return p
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

### Visual source notes



Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 97 -->

# PDF p. 97

Any program that has to run as an application-i.e., any files with a main() function -must be in the main package. There may be other files containing structs, functions, types, etc. also in the main package. And there may be other packages. This general structure of a Go program is shown in Figure 5-1.



Figure 5-1. Structure of a typical Go program, showing the hierarchy of program module, packages, and files



We run our tests using go test . command. We do not need to run  anything  the  via  the go  run command-which  would  have required a main() method in the main package. That's why we don't have a main() method anywhere.

Our program has these (and only these) files in our go folder:



We generated the go.mod file  back  in  Chapter  0,  by  running  the go mod init tdd command. Here are the contents of the go.mod file, shown in their glorious entirety:

module tdd

`go 1.17`

We are reminded of the fact that our module is named tdd every  time  we run our tests. The last couple of lines of every successful test run are virtually identical:

### Original PDF monospaced lines

```text
go
├── go.mod
├── money.go
├── money_test.go
└── portfolio.go
```

### Visual source notes

Go hierarchy: a program has a Go module identified by its qualified name; named packages hold structs, functions and types. Package main contains main().

Preface’s orange insect icon identifying important information.

[Original PDF p. 97 — asset-27-p0097 no Drive](https://drive.google.com/file/d/17nzxeZMBiUgMrPMZ-GRaXZu2iBavHoWm/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-27-p0097.png`

<!-- PDF_PAGE: 98 -->

# PDF p. 98

0



The execution time, omitted here, is also shown for actual test runs.

That tdd in the last line isn't an appreciation for our newly acquired skill (although it's fine to interpret it that way); it's simply the name of the module declared in the first line of the go.mod file.

Inside this tdd module, all our code is in the main package. Because everything is in the  same  package,  there  is  no  need  to import either  of  our  classesMoney or Portfolio -in our test code. The test code is able to 'see' these classes by virtue of being in the same package. The only import statement  we  need  is  for  the testing package so that we may access the struct T defined in it.

Figure 5-2 shows the current structure of our code.

Figure 5-2. The test and production code are in the main package; therefore, the dependencies among them are implicit and do not require import statements



## Creating a Package

We have separate source files, but all our code is still in one and the same packagemain . Let's now separate our production code into a new package.

We  create  a  subfolder  named stocks under go/src folder  and  move  the  files money.go and portfolio.go into it. Our folder structure looks like this:

### Original PDF monospaced lines

```text
PASS
ok      tdd ...
```

### Visual source notes

Before refactor: package main contains money_test.go and Money and Portfolio concepts. The test references them implicitly and imports the standard testing package.

[Original PDF p. 98 — asset-28-p0098 no Drive](https://drive.google.com/file/d/1RhdcS1JE6gRmH3imONlRhdjMl-AY9Iuq/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-28-p0098.png`

<!-- PDF_PAGE: 99 -->

# PDF p. 99

```
go
├── go.mod
├── money_test.go
└── stocks
    ├── money.go
    └── portfolio.go
```

The folder stocks takes on added significance by being a subfolder in a module-it is also a package. This means that the files in it now belong to a package whose name is also stocks . We can see evidence of this if we try to run our tests from the go folderwe get a bunch of undefined: Money and undefined: Portfolio errors. We need to modify our source files to reflect the new package structure.

In portfolio.go and money.go , we replace the top line, which currently says package main , with the correct package name:

```
package stocks
```

In money\_test.go , we add an import statement for our newly created package using its  fully  qualified  name: tdd/stocks .  The import section  in test\_money now looks like this:

```
import (
    "testing"
    "tdd/stocks"
)
```



The fully qualified name of a package starts with the module name containing the package.

Hmm…we still have all the errors we got last time, plus an additional one: imported and not used: "tdd/stocks" . In fact, the go test tool seems to give up after printing a handful of errors and politely tells us too many errors at the end. Things are not trending in the right direction, as they say in the stock market!

We spot a hint: the other package we have imported since the very beginning, test ing , requires us to prefix the package name before referring to the struct T . We need to do the same to refer to the structs within our stocks folder. Since tdd/stocks is a long and rather unwieldy name, we first give it an alias s .

```
import (
    "testing"
    s "tdd/stocks"
)
```

We use s as an alias for the tdd/stocks package. 0

|

### Visual source notes



Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 100 -->

# PDF p. 100

We change all references to Money and Portfolio in test\_money.go to s.Money and s.Portfolio . For example, here's the signature of the assertEqual method:

```
func assertEqual(t *testing.T, expected s.Money, actual s.Money) {
...
}
```



Prefixing  all  occurrences  of Money and Portfolio with s. -the package name alias

0

Are we done? Let's run our tests and see.

Yelp! There are 'too many errors, ' repeatedly informing us that amount and currency are no longer accessible:

```
... cannot refer to unexported field 'amount'
        in struct literal of type stocks.Money
... cannot refer to unexported field 'currency'
        in struct literal of type stocks.Money
...
... too many errors
```

Looks like moving the Money struct into its own package has caused reference errors because Money ' s fields are no longer in scope. What should we do?

## Encapsulation

This  is  exactly  where  we  wanted  to  be!  Previously,  because  all  the  code  was  in  the same (i.e., main ) package, everything was freely accessible to everything else. By packaging Money and Portfolio in  the stocks package, we are now compelled to think about encapsulation.

We'd like to specify the amount and currency fields in the Money struct once when creating the struct, but they will not be modifiable thereafter. In software parlance, we' d like to make the Money struct immutable . The way to do this is to provide some additional behavior to Money :

Make amount and currency accessible only from within Money struct and not from outside

Create a public New function to initialize the Money struct

We have already-and somewhat inadvertently-accomplished the first item on this list. Let's do the other one.

|

<!-- PDF_PAGE: 101 -->

# PDF p. 101

'Immutability' is a design dictum that requires that the state of an entity be defined exactly once-when it's created-and not modified thereafter. It's a cornerstone of functional programming and a useful idiom across programming languages.

To the money.go file,  let' s  add a function named NewMoney .  It  takes an amount and a currency , creates a Money struct from these two values, and returns it:

```
func NewMoney(amount float64, currency string) Money {
    return Money{amount, currency}
}
```

Notice that we can access the fields of the Money struct in NewMoney , because this function is in the same package as Money .

Now let's change all the occurrences in money\_test.go where Money is created to call NewMoney instead:

```
fiveDollars := s.NewMoney(5, "USD")
```

We change all occurrences, taking extra care to keep the same parameter values for all these calls to NewMoney !

After correctly changing all such occurrences, we get back to green tests. Splendid!

That's all fine and dandy, but there is a bit of curious behavior. We cannot access the fields in the Money struct from outside the stocks package, so how are we able to successfully compare different Money structs in the assertEqual method?

The answer lies in the way Go compares two different structs when the == and != operators are used. Two structs are equal if all the corresponding fields of both are equal.  Thus,  it  is  possible  to  compare Money structs  without  being  able  to  directly access their fields from outside the package where the struct is defined.



Some  Go  types,  like  slices,  maps,  and  functions,  are  inherently non-comparable and will raise a compilation error if we attempt to compare Go structs containing them.

火

## Removing Redundancy in Tests

We have two tests for multiplication, and one each for division and addition.

Given the criteria in Chapter 4, let's delete the TestMultiplicationInDollars .  This way, we have three tests, each one for a different currency. We'll rename the remaining multiplication test as TestMultiplication .

|

### Visual source notes



Preface’s green lizard icon identifying a practical tip. | Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 102 -->

# PDF p. 102

## Committing Our Changes

We have added code and moved files around. It's particularly important to commit our changes to our Git repo:



```
git add . git commit -m "refactor: moved Money and Portfolio to stocks Go package" The output should verify that three files were changed: [main b67ab66] refactor: moved Money and Portfolio to stocks Go package 3 files changed, 75 insertions(+), 71 deletions(-) rewrite go/money_test.go (69%) create mode 100644 go/stocks/money.go create mode 100644 go/stocks/portfolio.go
```

- The 69% is the similarity index: the percentage of the file that's unchanged. 0

## Where We Are

We revisited the tdd module we generated in Chapter 0. We created a new package named stocks and  moved  all  the  production  code  into  this  package.  Partitioning code this way forced us to explicitly indicate the dependency from test code to production code-and ensure that there is no dependency in the other direction. We also deleted one of the tests that didn't add much value.

Figure 5-3 shows the resulting structure of our code.



The  code  for  this  chapter  is  in  a  branch  named  'chap05'  in  the GitHub repository.

|

### Original PDF monospaced lines

```text
git add .
git commit -m "refactor: moved Money and Portfolio to stocks Go package"
```

```text
[main b67ab66] refactor: moved Money and Portfolio to stocks Go package
 3 files changed, 75 insertions(+), 71 deletions(-)
 rewrite go/money_test.go (69%)
 create mode 100644 go/stocks/money.go
 create mode 100644 go/stocks/portfolio.go
```

### Visual source notes



Preface’s green lizard icon identifying a practical tip. | Git logo marks a source-control step in the example.

<!-- PDF_PAGE: 103 -->

# PDF p. 103

Figure 5-3. The production code is now in its own package; therefore, the dependency from test code to production code is explicitly declared Figure 5-3. The production code is now in its own package: therefore. the dependency



### Visual source notes

After refactor: package stocks contains Money and Portfolio. money_test.go explicitly imports stocks and the standard testing package.

[Original PDF p. 103 — asset-29-p0103 no Drive](https://drive.google.com/file/d/12JNVP6zGeZkY7ScYgTQuXzb4eF6j0fSp/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-29-p0103.png`

<!-- PDF_PAGE: 104 -->

# PDF p. 104

<!-- Visually blank or decorative page; see the original PDF. -->
