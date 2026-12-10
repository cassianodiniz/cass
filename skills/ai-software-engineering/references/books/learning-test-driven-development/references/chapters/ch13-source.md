# Continuous Integration

<!-- PDF_PAGE: 199 -->

# PDF p. 199

## CHAPTER 13 Continuous Integration

The principle of continuous integration applies as well to testing, which should also be a continuous activity during the development process.

-Grady Booch et al., Object-Oriented Analysis and Design with Applications (Addison-Wesley, 2007)

With continuous integration, your software is proven to work (assuming a sufficiently comprehensive  set  of  automated  tests)  with  every  new  change-and  you  know  the moment it breaks and can fix it immediately.

-Jez Humble and David Farley, Continuous Delivery (Addison-Wesley, 2010)

Software  entropy,  like  its  counterpart  in  thermodynamics,  is  the  principle  that  the degree of disorder in a system tends to increase over time. There may be no way out of entropy in physics-the second law of thermodynamics forbids it. Is there a way to stem entropy in software?

Our best current defense against the ruinous effects of code chaos is continuous delivery (CD) . The term comes from the first principle behind the Agile Manifesto, which places customer satisfaction through the 'early and continuous delivery of valuable software' as the highest priority.

A related term that precedes the Agile Manifesto by about a decade is continuous integration (CI) ,  coined  by  Grady  Booch and refined by Kent Beck, Martin Fowler, Jez Humble, David Farley, and others. In a team with more than one developer, the reliable integration of code is even more vital, and thus should be done frequently. 1

1 Martin Fowler defines continuous integration as 'a software development practice where members of a team integrate their work frequently, usually each person integrates at least daily-leading to multiple integrations per day. '

<!-- PDF_PAGE: 200 -->

# PDF p. 200

For continuous integration to exist, there must be automated tests. How else would we know that new changes have been 'integrated' with existing code, for no amount of  manual  effort  can  'continuously'  test  software  as  it  grows.  This  point  is  vital enough to be emphatically restated.



There is no continuous integration without automated tests.

火

To get even more value out of the unit tests we've written thus far, we can run them as part of a continuous integration build process. This can be done using a wide variety of tools. In this penultimate chapter, we'll set up a continuous integration server using GitHub Actions.

## Core Concepts

Continuous  integration  is  the  first  phase  in  a  software  maturity  continuum  which evolves to continuous deployment and culminates in continuous delivery. Thus, CI is the first evolutionary step toward continuous delivery.

Figure 13-1 shows the general overview of continuous integration, deployment, and delivery (CI/CD).

### Visual source notes



Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 201 -->

# PDF p. 201

Figure 13-1. Continuous integration and continuous deployment are evolutionary precursors to continuous delivery Figure 13-1. Continuous integration and continuous deplovment are evolutionary pre-



### Visual source notes

CI commits and validates source, tests it, and stores artifacts. Continuous deployment validates, deploys and tests artifacts in non-production. Continuous delivery adds a validated production deployment and switching users to the new release.

[Original PDF p. 201 — asset-36-p0201 no Drive](https://drive.google.com/file/d/1TMY4pUlqHNDckIFmres9y2IoyxwryDLI/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-36-p0201.png`

<!-- PDF_PAGE: 202 -->

# PDF p. 202

## Version Control

Continuous integration requires that all code that's needed to build the software be stored in a version control system.

A version control system must provide, at minimum, the following features:

1. Storing  current  (latest)  revisions  of  files  and  folders  in  any  arbitrary  structure and depth.
2. Storing these files and folders under a unified 'repository' and not merely as disparate elements.
3. Storing  old  (historic)  revisions  of  files  and  folders-including  those  that  have been subsequently deleted, renamed, moved, or otherwise modified.
4. Discrete and chronological versioning of all revisions-up to and including the current revision-of all these files and folders so that it's easy and unambiguous to track the history of any one file over time.
5. Ability  to  push  (commit)  changes  to  the  code  repository  in  a  deterministic manner. (That is, a push should be accepted or rejected based on clear rules.)
6. Ability to query the code repository to detect any fresh changes.
7. Providing a CLI for the 'push code, ' 'pull code, ' and 'query changes' features.

In addition, these features are highly desirable:

8. Storing  multiple  independent  branches  in  the  code  repository,  where  branches can be created (forked), deleted, and rejoined (merged) with other branches.
9. Ability  to  resolve  conflicts  (which  happen  when  two  or  more  incompatible changes are made to the same file/folder).
10. Providing all these features in the CLI, without the need to resort to a GUI. This facilitates automation.
11. Supporting or providing a GUI for users who need/prefer it. This facilitates widespread adoption.

In common practice, each member of a development team regularly commits their code to one (or more) shared code repositories. Each person may commit code several times during a typical workday, leading to dozens (or even scores) of CI builds running daily.

A version control system like Git provides all the features listed above and many others. Git can be used as a distributed version control system with no centralized repository-individual  developers  share  code  with  each  other  in  a  peer-to-peer  fashion. Git's 'patch' feature can be used to share changes with other team members using any existing, out-of-band mechanism, e.g., shared network folders or even email.

<!-- PDF_PAGE: 203 -->

# PDF p. 203

For  the  purpose  of  enabling  CI,  it's  much  more  common  to  have  a centralized Git server to which all developers connect. This centralized Git server contains the definitive and canonical code repositories. All other team members are expected to push code to, and pull code from, this centralized Git server.

With a centralized  Git  server,  it's  fairly  common  (bordering  on  universal)  to  use  a platform  as  a  service  (PAAS)  provider 2 instead  of  installing  and  maintaining  a  Git server of one's own. The ready availability of PAAS Git providers, including several that  offer  a  generous  'zero-price'  tier-such  as  GitHub,  GitLab,  and  Bitbucketmakes this an irresistible option.

## Build Server and Agent

Automatically running the build takes multiple processes:

1. A build server process to regularly monitor the version control system and detect any changes
2. A build agent process to run a build whenever there are changes
- There may be multiple build agent processes to run builds concurrently, run them  on  different  operating  systems,  or  build  them  with  different  sets  of dependencies.

Typically, the build server conscripts one build agent for each build that needs to run. The  build  agents  are  independent  of  (and  therefore,  unaware  of  the  existence  of) other build agents.

In this book, we'll use the build server and build agents provided by GitHub Actions. We will  use  declarative  programming  to  indicate  which  build  agents  we  need  and what should be installed on them. This declarative style is common in CI/CD systems-like GitHub Actions-which provide cloud-based build agents.

If the build agents are independent of each other, how do they share artifacts? This is where an artifact repository comes in.

## Artifact Repository

To share build artifacts between build agents, an artifact repository is used. In principle,  an  artifact  repository  is  a  shared  filesystem  that  each  build  agent  can  access. Advanced features provided by an artifact repository may include versioning of each build  artifact,  seamless  backup  of  artifacts  for  recoverability,  and  fine-grained read/write privileges (i.e., allowing specific build agents or other processes read-only or read-write access, as needed).

2 This is a good primer for PAAS.

<!-- PDF_PAGE: 204 -->

# PDF p. 204

To share build artifacts between build agents, an artifact repository is used. In principle,  an  artifact  repository  is  a  shared  filesystem  that  each  build  agent  can  access. Advanced features provided by an artifact repository may include versioning of each build  artifact,  seamless  backup  of  artifacts  for  recoverability,  and  fine-grained read/write privileges (i.e., allowing specific build agents or other processes read-only or read-write access, as needed).

The artifact repository is similar to the version control system inasmuch as both are used to store and version files and folders. The two could even share the same underlying implementation. The key difference is in what they are used to store. The version  control  system  is  used  to  store  source  files  that  are  authored  and  managed directly by the developers crafting the software. The artifact repository, in contrast, stores files generated by the act of building the software. Many of these files are binaries-executable programs, libraries, and data files. However, other generated files are not binary: API and code documentation, test results, and even source files generated during the build process. Regardless of whether the files are binary (i.e., not meant for human eyes) or human readable, storing them in the artifact repository ensures they are kept separate from the source files-the fountainhead of the software system.



A transpiler is a program that generates new source files, often in a different  language,  from  given  source  files.  The  generated  source code may be stylized for readability (e.g., JavaScript generated from CoffeeScript)  or  minimized  for  size  or  other  considerations  (e.g., minification  of  CSS  or  JavaScript  files  before  loading  in  a  web browser).

We do not need an artifact repository in this chapter, because we do not have any artifacts to share between different builds. However, GitHub does provide a mechanism  to  store  build  artifacts  using  the  same  code  repository  that  stores  the  source code.

## Deployment Environment

After a successful CI build has run in a build agent, the build artifacts thus generated need to be deployed into a deployment environment . This allows these artifacts to be tested  (mostly  by  automated  tests  but  also  by  people)  and  released  to  end  users (mostly people but also automated systems).

The deployment of build artifacts to one or more deployment environments is a key step in achieving continuous deployment and continuous delivery.

In  this  chapter,  we'll  focus  on  the  first  phase:  continuous  integration.  Continuous deployment and continuous delivery-deploying the packaged software in an environment and ensuring that it is delivered to the end users-are out of the scope of this book.

### Visual source notes



Preface’s green lizard icon identifying a practical tip.

<!-- PDF_PAGE: 205 -->

# PDF p. 205

## Putting It All Together

We'll use GitHub Actions to add continuous integration to our project. This requires us to set up and verify a GitHub account, and possibly change some configuration information  (e.g.,  two-factor  authentication  and/or  SSH  keys).  These  steps  aren't directly relevant to the act of setting up a CI pipeline, and more properly belong in a book on GitHub. The remainder of this chapter focuses on the steps to get our code working in a continuous integration pipeline.

Here are the steps to build a CI pipeline for our code:

1. Create and/or verify our GitHub account.
2. Create a new project in GitHub.
3. Push our code repository to GitHub.
4. Prepare the source code for CI build scripts.
5. Create a CI build script for each language (Go, JavaScript, and Python).
6. Push the build scripts to GitHub.

## Create Your GitHub Account

To  create  a  CI  pipeline  using  GitHub  Actions,  we  need  a  GitHub  account.  If  you already have a GitHub account, great! You may skip this section.

If you don't have a GitHub account, create one by visiting https://github.com . You do not need to pay anything for a free account, which is enough for our needs. (A free GitHub account is sufficient for many individual developers, as it allows unlimited public and private repositories and 2000 GitHub Actions minutes per month.



Every minute (or fraction thereof) of activity using GitHub Actions counts toward your monthly quota, which is 2,000 minutes for the free GitHub plan.

All you need to create a GitHub account is a valid email address. It's strongly recommended that you set up two-factor authentication, which can be done in a variety of ways. See GitHub's documentation for more details.

### Visual source notes



Preface’s green lizard icon identifying a practical tip.

<!-- PDF_PAGE: 206 -->

# PDF p. 206

## Verify Your GitHub Account

Make sure you can log in to your GitHub account. If you decide to use the SSH protocol to interact with GitHub, you'll need to generate and add an SSH key. If you have other projects on GitHub and you regularly push and pull code to them, you probably don't need to do much by way of verifying your GitHub account.



Using SSH allows you to designate specific devices-such as your development computer-as trusted by GitHub. This means you can forgo specifying your username and personal access token at each visit.

If you haven't used your GitHub account in a while, you may want to fork a repo to verify your account is in pristine working condition. Go to https://github.com/saleem/ tdd-book-code and use the 'Fork' option to fork the repo. See Figure 13-2.

Figure 13-2. Fork a repository, like the one containing the code for this book, to verify that your GitHub account is working as expected



Of course, you'll use your handwritten (and highly cherished) code for the rest of this chapter-not the prefabricated and intellectually unsatisfying code you forked from this book's GitHub site! The purpose of forking is to verify that your GitHub account is working correctly.

## Push Code Repository to GitHub

Up until the end of the preceding chapter, we regularly committed our code to our local Git repository. Now is the time to push our code repository to GitHub. The conceptual difference between these two actions is shown in Figure 13-3.

### Visual source notes

Historical GitHub repository screen locating Fork in the repository toolbar.

Preface’s green lizard icon identifying a practical tip.

[Original PDF p. 206 — asset-37-p0206 no Drive](https://drive.google.com/file/d/1nibh7JhMG9ybceNT7poaVA5Og5ZGiuq4/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-37-p0206.png`

<!-- PDF_PAGE: 207 -->

# PDF p. 207

Figure 13-3. The difference between committing code to a local repository and pushing code to a remote repository



We first create a project in GitHub that will house all the code in our local code repo. To do this, we click the 'New Repo' button. This starts a short (two-screen) workflow to create a new repository.

Figure 13-4 shows the first screen. This is where we enter the repository name. We use tdd-project for  the  name,  which  is  the  same  name  as  our  TDD  Project  Root folder. This makes things easier for us to remember. We also have the choice to make the repository private so no one else can see it, or leave it public so we can collaborate on it with others. Do not select any of the options under the 'Initialize this repository with' heading. We already have a repository with several files in it.

### Visual source notes

git commit records changes in the local Git repository; git push transfers commits to the remote GitHub repository.

[Original PDF p. 207 — asset-38-p0207 no Drive](https://drive.google.com/file/d/1pC5p42uwP5jX2bfYcBBeG8j1rV4WhnLa/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-38-p0207.png`

<!-- PDF_PAGE: 208 -->

# PDF p. 208

Figure 13-4. First step of creating a new repository on GitHub Figure 13-4. First step of creating a new repositorv on GitHuh



The second screen shows the quick setup guide. We will use the instructions under the section '…or push an existing repository from the command line,' as shown in Figure 13-5.

The command-line instructions in this section are already configured for your GitHub account name-you can simply copy and paste the three lines of code verbatim. Leave the  browser  screen  as  it's  shown  in  Figure  13-5  and  use  the  commands  in  a shell window to push your code to GitHub.

### Visual source notes

Historical GitHub repository creation screen showing name, optional description and private visibility selected.

[Original PDF p. 208 — asset-39-p0208 no Drive](https://drive.google.com/file/d/1qB_fRUFXN8_LTYwq7TmRFPl6ETfgL18N/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-39-p0208.png`

<!-- PDF_PAGE: 209 -->

# PDF p. 209

Figure 13-5. Second step of creating a new repository on GitHub Figure 13-5. Second step of creating a new repositorv on GitHuh.



Figure 13-6 shows the results of the three commands for my GitHub repo. Notice that the first two commands silently succeed. The third commandgit push -u origin main -produces some output on the screen.

Figure 13-6. Pushing code from our local Git repository to the GitHub repository



|

### Visual source notes

Historical GitHub quick-setup screen distinguishes local repository creation from pushing an existing local repository.

Terminal screenshot of adding an origin, naming the main branch, and pushing it, with remote branch-tracking confirmation.

[Original PDF p. 209 — asset-40-p0209 no Drive](https://drive.google.com/file/d/1PQKmy-lNDz-7G6fMKiCk03h0-1eZjg2f/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-40-p0209.png` · [Original PDF p. 209 — asset-41-p0209 no Drive](https://drive.google.com/file/d/1YFwNJgGe_YPWwuESNoA6imC4XZpjn5vy/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-41-p0209.png`

<!-- PDF_PAGE: 210 -->

# PDF p. 210

After  you've  successfully  pushed  your  code  to  GitHub,  simply  refresh  the  browser window that previously showed the commands (shown in Figure 13-5). The contents of that browser page should change, showing you the code you just pushed, as seen in Figure 13-7.

Figure 13-7. Code after it's been pushed to the GitHub repository



Our  code  is  ready  to  be  spruced  up  with  the  awesomeness  that  is  continuous integration!

## Prepare for CI Build Scripts

Our code has different folders with source code for the three languages. Here's the complete folder structure under the TDD\_PROJECT\_ROOT folder:



### Additional original source recovered from the PDF

```text
After you’ve successfully pushed your code to GitHub, simply refresh the browser
window that previously showed the commands (shown in Figure 13-5). The contents
of that browser page should change, showing you the code you just pushed, as seen in
Figure 13-7.




Figure 13-7. Code after it’s been pushed to the GitHub repository

Our code is ready to be spruced up with the awesomeness that is continuous
integration!

Prepare for CI Build Scripts
Our code has different folders with source code for the three languages. Here’s the
complete folder structure under the TDD_PROJECT_ROOT folder:
      tdd-book-code
      ├── go
      │   ├── go.mod
      │   ├── money_test.go
      │   └── stocks
      │       ├── bank.go
      │       ├── money.go
      │       └── portfolio.go
      ├── js
      │   ├── bank.js
      │   ├── money.js
      │   ├── portfolio.js
      │   └── test_money.js
      └── py
          ├── bank.py



178   |   Chapter 13: Continuous Integration
```

### Original PDF monospaced lines

```text
tdd-book-code
├── go
│   ├── go.mod
│   ├── money_test.go
│   └── stocks
│       ├── bank.go
│       ├── money.go
│       └── portfolio.go
├── js
│   ├── bank.js
│   ├── money.js
│   ├── portfolio.js
│   └── test_money.js
└── py
    ├── bank.py
```

### Visual source notes

Historical GitHub file listing after push, with go, js and py directories.

[Original PDF p. 210 — asset-42-p0210 no Drive](https://drive.google.com/file/d/1yX22RnzfRNSvzJTNJf_ISAWqN0P6CXKv/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-42-p0210.png`

<!-- PDF_PAGE: 211 -->

# PDF p. 211

├── money.py ├── portfolio.py └── test\_money.py

Our CI build scripts will be in a new folder, actually, a new subfolder in a new folder. It  needs  to  be  named .github/workflows .  Pay  attention  to  the . in  the  front!  It's imperative that this folder be created exactly as named.



The continuous integration scripts using GitHub workflows must be in a folder named .github/workflows under the TDD\_PROJECT\_ROOT .

To create this folder, type the following command  in the shell, from the TDD\_PROJECT\_ROOT :

mkdir -p .github/workflows

This will create both the .github folder and the workflows folder underneath it, all at once.

Our CI scripts will be in YAML format. Our YAML scripts for Go, JavaScript, and Python will follow a similar structure, which is shown in the following code fragment:

```
name: Name of script
on:
  push:
    branches: [ main ]
jobs:
  build:
    name: Build
    strategy:
      matrix:
...
        platform: [ubuntu-latest, macos-latest, windows-latest]
    runs-on: ${{ matrix.platform }}
    steps:
    - name: Set up language-specific environment
...
    - name: Check out code
      uses: actions/checkout@v2
    - name: Test
      run:...
      shell: bash
```

- A meaningful name for the entire script.
- The script runs on each push to the main branch.

### Original PDF monospaced lines

```text
    ├── money.py
    ├── portfolio.py
    └── test_money.py
```

### Visual source notes



Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 212 -->

# PDF p. 212

4

- There is only one job in each script, named Build .
- We use a matrix build strategy , allowing us to build on multiple operating systems and language versions.
- We  signal  our  intent  to  use  the  'latest'  versions  of  Ubuntu,  macOS,  and Windows operating systems in the matrix.platform variable.
- The previously defined matrix.platform variable is used here to run the build.
- There will be exactly three steps in our build job for each CI script.
- First step: language-specific environment configuration will be done here.
- Second step: this is how we'll check out code, regardless of language.
- Third step: language-specific commands will run the tests here.
- We specify that the Bash shell should be used for the preceding commands in the third step. 11



YAML-a recursive and defiant acronym for 'YAML Ain't Markup Language'-is a data serialization standard widely used for configuration files like our continuous integration scripts. Its official website is https://yaml.org .

火

The  script  structure  is  dense  but  packs  a  lot  of  punch!  Let's  analyze  its  various components.

The first line is the name of the script. The property name is  used in many places in this script. Names can be anything we want; therefore, it's best to name it something that will describe the purpose of the script well. We'll name each script after the language for which it is intended.

Next  we  describe  when  the  script  should  run.  The on:  {push:  {branches: [ main ]}} section  dictates  that  the  script  should  run  on  every push to  the main branch. 3

Next we define our jobs section. There is exactly one job in each script: build .  We chose 'Build' as the name of this job. We choose a 'matrix strategy' for our builds. A

3 The single-line representation of a YAML dictionary requires curly braces. Alternately, we can use multiple lines with indentation, as we'll do in the actual YAML files. Here is a basic tutorial on YAML.

### Visual source notes



Preface’s orange insect icon identifying important information.

<!-- PDF_PAGE: 213 -->

# PDF p. 213

matrix strategy is a powerful feature provided by GitHub Actions: it allows us to run the  same  build  on  multiple  operating  systems,  language  compilers,  etc.  This  is immensely helpful to ensure that our code builds and runs on a variety of environments, not just the one we are currently using. If you have ever heard any rendition of the 'it works on my machine' joke, you know how important this feature is!

Our matrix comprises two dimensions: operating systems and language compilers. We'll  choose  the  three  popular  families  of  operating  systems  for  each  language: Ubuntu, macOS, and Windows. The compiler dimension will vary for each language. The runs-on property ensures that our build will run on each of these three operating systems.

Figure 13-8 shows the general formulation of the matrix.

Figure 13-8. General build strategy matrix



The last section lists the steps in  our  build  process.  Each  CI  script  will  have  three steps, the first and last of which are language specific:

1. The first step will set up the build environment needed by that language.
2. The second step, checking out the code from the GitHub repository, is identical for all three build scripts. This step uses the checkout action provided by GitHub Actions.
3. The last step runs the tests for the specific language. This step will look familiar to us: it will include commands to run the tests for each language that we have used throughout this book.

### Visual source notes

General build-strategy matrix with two compiler versions and three operating systems: Ubuntu, macOS and Windows, six combinations.

[Original PDF p. 213 — asset-43-p0213 no Drive](https://drive.google.com/file/d/1fj0KR8DV_hhVpoBZsv8iqmUrF-FFOSrM/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-43-p0213.png`

<!-- PDF_PAGE: 214 -->

# PDF p. 214

There  are  many  readily  available  GitHub  Actions  written  by  an active community of developers. We'll use several of these actions in our CI build scripts. See https://github.com/actions for details.

火

With this overview of the structure of CI build script and YAML behind us, let's get to the business of writing the specific build scripts for each of our three languages.

## Go

For Go, we will choose to support versions 1.16 and 1.17 of the language. Even though we have consistently used Go 1.17 to build the code in this book, it's valuable to support two versions of the language. Go's release history states that the two most recent major releases are supported.



For the first build step, we'll use the setup-go action published by GitHub Actions to set up our Go environment.

For the third build step, we'll do four different tasks:

1. Set the GO111MODULE environment variable to on .
2. Set the GOPATH environment variable to an empty string.
3. Switch to the go directory under TDD\_PROJECT\_ROOT .
4. Run our tests with the tried and tested go test -v ./... command. 4

All these tasks are familiar to us. We encountered the first two back in Chapter 0. The other two we've used throughout our work.

With these special considerations for Go understood, we create a file named go.yml in the .github/workflows folder. Here are the full contents of that file:

```
name: Go CI
on:
  push:
    branches: [ main ]
jobs:
  build:
    name: Build
    strategy:
      matrix:
        go-version: [1.16.x, 1.17.x]
        platform: [ubuntu-latest, macos-latest, windows-latest]
```

4 Recall that the three dots in go test -v ./... are to be typed in literally; they do not represent any omitted code!

|

### Visual source notes



Preface’s orange insect icon identifying important information. | Go language marker, shown as the Go gopher.

<!-- PDF_PAGE: 215 -->

# PDF p. 215

- Name of the Go CI script. 0
- The two versions of Go we support.
- We use version v2 of the prefabricated setup-go action.
- This refers to the go-version property defined above.
- The run tasks are run in succession using the pipe | operator.
- Setting GO111MODULE to "on" .
- Clearing out GOPATH by setting it to an empty string.
- Switching to the go folder.

Running all our Go tests.

That's it: our CI build script for Go is ready.

## JavaScript

We have targeted our JavaScript code for Node.js versions 14 and 16. We'll use the latest minor releases of these versions in our matrix .

For the first build step, we'll use the setup-node action published by GitHub Actions to set up our Node.js environment.

For the third build step, we'll use our familiar node js/test\_money.js command to run all the JavaScript tests.

### Additional original source recovered from the PDF

```text
        runs-on: ${{ matrix.platform }}
        steps:
        - name: Set up Go ${{matrix.go-version}}
          uses: actions/setup-go@v2
          with:
            go-version: ${{matrix.go-version}}
        - name: Check out code
          uses: actions/checkout@v2
        - name: Test
          run: |
            export GO111MODULE="on"
            export GOPATH=""
            cd go
            go test -v ./...
          shell: bash

    Name of the Go CI script.

    The two versions of Go we support.

    We use version v2 of the prefabricated setup-go action.

    This refers to the go-version property defined above.

    The run tasks are run in succession using the pipe | operator.

    Setting GO111MODULE to "on".

    Clearing out GOPATH by setting it to an empty string.

    Switching to the go folder.

    Running all our Go tests.
That’s it: our CI build script for Go is ready.

JavaScript
We have targeted our JavaScript code for Node.js versions 14 and 16. We’ll use the
latest minor releases of these versions in our matrix.
For the first build step, we’ll use the setup-node action published by GitHub Actions
to set up our Node.js environment.
For the third build step, we’ll use our familiar node js/test_money.js command to
run all the JavaScript tests.




                                                               Putting It All Together   |   183
```

### Original PDF monospaced lines

```text
    runs-on: ${{ matrix.platform }}
    steps:
    - name: Set up Go ${{matrix.go-version}}
      uses: actions/setup-go@v2
      with:
        go-version: ${{matrix.go-version}}
    - name: Check out code
      uses: actions/checkout@v2
    - name: Test
      run: |
        export GO111MODULE="on"
        export GOPATH=""
        cd go
        go test -v ./...
      shell: bash
```

<!-- PDF_PAGE: 216 -->

# PDF p. 216

We create a file  named js.yml in  the .github/workflows folder  incorporating  the aforementioned configuration details. Here are the full contents of that file:

```
name: JavaScript CI
on:
  push:
    branches: [ main ]
jobs:
  build:
    name: Build
    strategy:
      matrix:
        node-version: [14.x, 16.x]
        platform: [ubuntu-latest, macos-latest, windows-latest]
    runs-on: ${{ matrix.platform }}
    steps:
    - name: Set up Node.js ${{ matrix.node-version }}
      uses: actions/setup-node@v2
      with:
        node-version: ${{ matrix.node-version }}
    - name: Check out code
      uses: actions/checkout@v2
    - name: Test
      run: node js/test_money.js
      shell: bash
```

- Name of the JavaScript CI script.
- The two versions of Node.js we support.
- We use version v2 of the prefabricated setup-node action.
- This refers to the node-version property defined above.
- Running all our JavaScript tests. 5

With  these  configuration  changes  saved,  our  CI  build  script  for  JavaScript  using Node.js is ready to be used.

## Python

The two most recent releases of Python as of late 2021 are 3.9 and 3.10. We'll target the latest minor release number for both of these, i.e., 3.9.x and 3.10.x.

For the first build step, we'll use the setup-python action published by GitHub Actions to set up our Python environment.

|



2

### Visual source notes



Python language marker, shown with the Python logo.

<!-- PDF_PAGE: 217 -->

# PDF p. 217

For the third build step, we'll use the by now familiar python py/test\_money.py -v command to run all the Python tests.

Let's create a file named py.yml in the .github/workflows folder with these configuration details. Here's how that file looks in its entirety:

```
name: Python CI
on:
  push:
    branches: [ main ]
jobs:
  build:
    name: Build
    strategy:
      matrix:
        python-version: [3.9.x, 3.10.x]
        platform: [ubuntu-latest, macos-latest, windows-latest]
    runs-on: ${{matrix.platform}}
    steps:
    - name: Set up Python ${{ matrix.node-version }}
      uses: actions/setup-python@v2
      with:
        python-version: ${{ matrix.python-version }}
    - name: Checkout code
      uses: actions/checkout@v2
    - name: Test
      run: python py/test_money.py -v
      shell: bash
```

- Name of the Python CI script.
- The two versions of Python we support.
- We use version v2 of the prefabricated setup-python action.
- This refers to the python-version property defined in .
- Running all our Python tests.

Our CI script for Python is now ready to be put to use.

## Committing Our Changes

With  the  continuous  integration  scripts  written  and  saved  in the .github/workflows folder,  we  can  now  commit  them  en masse to GitHub and watch them run:



A

|

### Visual source notes



Git logo marks a source-control step in the example.

<!-- PDF_PAGE: 218 -->

# PDF p. 218

- Adding all the new files in the .github/actions folder 0
- Committing our changes 2
- Pushing our changes to GitHub 3

This is where the magic happens!

Open up a web browser and go to your project on GitHub. Navigate to the ' Actions' tab of your project.



You should see something similar to what's shown in Figure 13-9.

Figure 13-9. All builds on the ' Actions' tab in our GitHub project



Voilà! Through GitHub Actions, we have run the CI scripts for each language, and unless we made any typos in our YAML files, things should be all green. We can navigate  to  different  builds  and  examine  the  details-the  layout  is  self-explanatory.  For example, Figure 13-10 shows what we see when we click on 'Go CI' on the left and then click on one entry in the list of commits.

### Additional original source recovered from the PDF

```text
      git add .
      git commit -m "feature: continuous integration scripts using GitHub Actions"
      git push -u origin main

      Adding all the new files in the .github/actions folder

      Committing our changes

      Pushing our changes to GitHub
This is where the magic happens!
Open up a web browser and go to your project on GitHub. Navigate to the “Actions”
tab of your project.

                     You can bookmark the “Actions” tab of your project, if you like: it
                     ends in “/actions”. For the GitHub repository accompanying this
                     book, the Actions tab is directly accessible at https://github.com/
                     saleem/tdd-book-code/actions.


You should see something similar to what’s shown in Figure 13-9.




Figure 13-9. All builds on the “Actions” tab in our GitHub project

Voilà! Through GitHub Actions, we have run the CI scripts for each language, and
unless we made any typos in our YAML files, things should be all green. We can navi‐
gate to different builds and examine the details—the layout is self-explanatory. For
example, Figure 13-10 shows what we see when we click on “Go CI” on the left and
then click on one entry in the list of commits.




186   |   Chapter 13: Continuous Integration
```

### Original PDF monospaced lines

```text
git add .
git commit -m "feature: continuous integration scripts using GitHub Actions"
git push -u origin main
```

### Visual source notes

GitHub Actions lists the separate Go CI, JavaScript CI and Python CI workflows and their runs.

Preface’s green lizard icon identifying a practical tip.

[Original PDF p. 218 — asset-44-p0218 no Drive](https://drive.google.com/file/d/1nbhZGCEk2sEgLEJKJZk4_PKhS-cbQ0hH/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-44-p0218.png`

<!-- PDF_PAGE: 219 -->

# PDF p. 219

Figure 13-10. Go builds for our GitHub project Figure 13-10. Go builds for our GitHuh proiect



Notice that there are six jobs that ran from this one commit. This is because of our strategy matrix. We have tested our Go code for each version of Go (1.16 and 1.17) on each operating system (Ubuntu, Windows, and macOS).

The JavaScript builds are shown in Figure 13-11. Again, we have six different jobs, corresponding  to  the  two  versions  of  Node.js  (14  and  16)  and  the  three  operating systems.

Figure 13-11. JavaScript builds for our GitHub project



### Visual source notes

Go example matrix: Go 1.16.x and 1.17.x on Ubuntu, macOS and Windows; all six jobs complete.

JavaScript example matrix: Node.js 14.x and 16.x on Ubuntu, macOS and Windows; all six jobs complete.

[Original PDF p. 219 — asset-45-p0219 no Drive](https://drive.google.com/file/d/1eXfeHoDoctOXqImTtu2EeawrO__nhKl7/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-45-p0219.png` · [Original PDF p. 219 — asset-46-p0219 no Drive](https://drive.google.com/file/d/1RocRH3OVdxnjMYFsDb7GV-TMCZ2W1IMI/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-46-p0219.png`

<!-- PDF_PAGE: 220 -->

# PDF p. 220

The Python builds are similar, as shown in Figure 13-12. Yet again, we have six different jobs, corresponding to the two versions of Python (3.9 and 3.10) and the three operating systems.

Figure 13-12. Python builds for our GitHub project



Pretty comprehensive, isn't it!

We can also drill down into the details of any of these 18 builds to see exactly what happened  at  each  step  of  any  one  build.  That's  a  lot  of  information.  To  illustrate, Figure 13-13 shows some details emitted by the build that ran our Go tests using Go version 1.17 on the Windows operating system.

What's more, not only have we successfully built and tested all our code once ,  we've also ensured that it will be built and tested every time we push a change to the main branch of our GitHub repository. That's continuous integration in a nutshell, and our code is better for it.

### Visual source notes

Python example matrix: Python 3.9.x and 3.10.x on Ubuntu, macOS and Windows; all six jobs complete.

[Original PDF p. 220 — asset-47-p0220 no Drive](https://drive.google.com/file/d/1vdgTjTBNd2fwCH0oOk9m8b38kNw8MylD/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-47-p0220.png`

<!-- PDF_PAGE: 221 -->

# PDF p. 221

Figure 13-13. Details of the Go v1.17 build on the Windows operating system Figure 13-13. Details of the Go v1. 17 build on the Windows operating system



### Additional original source recovered from the PDF

```text
Figure 13-13. Details of the Go v1.17 build on the Windows operating system




                                                             Committing Our Changes   |   189
```

### Visual source notes

GitHub Actions detail: selected Go 1.17.x Windows job, with checkout, Go setup and test logging. Consult the original crop for individual log lines.

[Original PDF p. 221 — asset-48-p0221 no Drive](https://drive.google.com/file/d/19QJLhvi_Ahqm1cmc2mmF9zcgFld7lLTw/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-48-p0221.png`

<!-- PDF_PAGE: 222 -->

# PDF p. 222

## Running GitHub Actions Locally

GitHub  Actions,  as  described  in  this  chapter,  provide  a  glorious  array  of  features: multiple operating systems, multiple compiler versions, and a wide range of actions in its marketplace to choose from. However, you do have to commit code to GitHub first to get all these benefits. You may want to run GitHub Actions locally on your computer before you commit changes to GitHub. It could be because of a slow or unreliable  network  connection.  Or  perhaps  you  want  to  conserve  the  number  of  GitHub Actions minutes you use per month. Regardless of the reasons, it is a legitimate question. Is there a way to have the best of both worlds: the power of GitHub Actions running locally on your computer?

The act tool  offers  a  fairly  good  solution.  Y ou  can  install  it  on  your  development computer and then simply type act in the shell to run it from the TDD\_PROJECT\_ROOT folder. The act tool downloads Docker images on your computer and uses them to run the GitHub Actions builds. 5 Even though windows-latest and macos-latest -two of the three operating systems we have used in this chapter-are unsupported as of late 2021, support for ubuntu-latest is there. If you like quick feedback (and who doesn't?), act may be an answer.

Figure 13-14  shows  the  first several lines of output  after using act in  our TDD\_PROJECT\_ROOT folder.  Notice  that  only  6  out  of  the  18  builds  are  supported:  2 each for Go, JavaScript, and Python on the Ubuntu operating system.

5 Docker is a suite of software tools that provides containers. It allows differences in operating systems, compilers, libraries, etc. to be neatly and reliably abstracted. It is a popular and strongly recommended mechanism to package and deploy applications.

<!-- PDF_PAGE: 223 -->

# PDF p. 223

Figure 13-14. The act tool run on our project, showing supported and unsupported platforms



## Where We Are

We're at end of our journey of writing code to solve the 'Money' problem. Chairete, nikomen ! 6

We have covered a lot of ground. We have written code, written tests, deleted and refined both, and added continuous integration. We deserve a collective pat on the back!

There's  something  more  that  we  deserve  and  need:  a  review  of  our  journey.  That's what we'll do in Chapter 14, the final chapter.

6 'Rejoice, we win!'-words made famous by Philippides after the battle of Marathon.

### Visual source notes

Historical act output shows local Ubuntu jobs and reports unsupported Windows and macOS runners.

[Original PDF p. 223 — asset-49-p0223 no Drive](https://drive.google.com/file/d/1wMDZanuKglN23D-rAMOe5oTThNjeaa6p/view?usp=drivesdk) `Imagens/learning-test-driven-development/asset-49-p0223.png`

<!-- PDF_PAGE: 224 -->

# PDF p. 224

<!-- Visually blank or decorative page; see the original PDF. -->
