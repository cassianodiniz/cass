# Cover, contents and preface

<!-- PDF_PAGE: 1 -->

# PDF p. 1

O'REILLY®

## Evals for AI Engineers Systematically Measuring and Improving

Al Applications Shreya Shankar &amp; Hamel Husain



### Visual source notes

O’Reilly cover. Title: Evals for AI Engineers. Subtitle: Systematically Measuring and Improving AI Applications. Shreya Shankar and Hamel Husain.

[Original PDF p. 1 — figure-p0001-01 no Drive](https://drive.google.com/file/d/1-pXE6uZpERaCf1pUTbpAF3XaCz6oMBT-/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0001-01.png`

<!-- PDF_PAGE: 2 -->

# PDF p. 2

## Praise for Evals for AI Engineers

Everyone wants to build AI applications, but if you want to build good ones, you probably need to read this book.

- Dr. Bryan Bischof, head of AI, Theory Ventures

Exactly what teams building LLM agents need: not academic benchmarks, but how to measure what matters in production and keep improving.

- Willis Vandevanter, AI security engineer, Terra Security

Most teams reach for metrics before they understand what their LLM application pipeline is actually doing wrong. Husain and Shankar reorder the process: analyze first, measure second. Their error analysis methodology, drawn from qualitative research coding, surfaces failure modes teams didn't know to look for. The LLM-as-judge coverage, with statistical correction for imperfect judges, is the most rigorous I've seen in practitioner books. The transition failure heatmap gives teams a practical tool for debugging agentic traces at each stage of execution. The CI/CD framework brings evaluation into production, with concrete patterns for catching regressions and model drift.

It's a must-read for every engineer shipping LLM systems. - Rudrendu Paul, applied AI/ML leader, Fortune 50, published author, Springer Nature, Elsevier, and IEEE

<!-- PDF_PAGE: 3 -->

# PDF p. 3

Hamel Husain and Shreya Shankar have written an indispensable resource for anyone in the industry building AI systems at high standards. I will hand Evals for AI Engineers to every engineer on my team. The Three Gulfs framework, the LLM-as-judge calibration methodology, and the chapter on collaborative evaluation give practitioners exactly what they need to keep pace with how fast this field moves. A required reading.

- Lorenzo Toni, lead data scientist, Amazon

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 4 -->

# PDF p. 4

## Evals for AI Engineers

## Systematically Measuring and Improving AI Applications

## Shreya Shankar and Hamel Husain



O'REILLY®

[OceanofPDF.com](https://oceanofpdf.com/)

### Visual source notes

O’Reilly publisher’s mark.

[Original PDF p. 4 — figure-p0004-01 no Drive](https://drive.google.com/file/d/1t4kLgNVVTSDfvjBAQfCPK_h88lutfR3g/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0004-01.png`

<!-- PDF_PAGE: 5 -->

# PDF p. 5

## Evals for AI Engineers

by Shreya Shankar and Hamel Husain Copyright © 2027 Hamel Husain and Shreya Shankar. All rights reserved. Published by O'Reilly Media, Inc., 141 Stony Circle, Suite 195, Santa Rosa, CA 95401. O'Reilly books may be purchased for educational, business, or sales promotional use. Online editions are also available for most titles (https://oreilly.com). For more information, contact our corporate/institutional sales department: 800998-9938 or corporate@oreilly.com. Acquisitions Editor: Nicole Butterfield Development Editor: Angela Rufino Production Editor: Katherine T ozer Copyeditor: Krsta T echnology Solutions Proofreader: Kim Cofer Indexer: Judith McConville Cover Designer: Susan Brown Cover Illustrator: José Marzan Jr. Interior Designer: David Futato Interior Illustrator: Kate Dullea October 2026: First Edition

<!-- PDF_PAGE: 6 -->

# PDF p. 6

## Revision History for the First Edition

- 2026-10-12: First Release

See https://oreilly.com/catalog/errata.csp? isbn=9798341660724 for release details. The O'Reilly logo is a registered trademark of O'Reilly Media, Inc. Evals for AI Engineers, the cover image, and related trade dress are trademarks of O'Reilly Media, Inc. The views expressed in this work are those of the authors and do not represent the publisher's views. While the publisher and the authors have used good faith efforts to ensure that the information and instructions contained in this work are accurate, the publisher and the authors disclaim all responsibility for errors or omissions, including without limitation responsibility for damages resulting from the use of or reliance on this work. Use of the information and instructions contained in this work is at your own risk. If any code samples or other technology this work contains or describes is subject to open source licenses or the intellectual property rights of others, it is your responsibility to ensure that your use thereof complies with such licenses and/or rights. 979-8-341-66072-4 [LSI]

[OceanofPDF.com](https://oceanofpdf.com/)

<!-- PDF_PAGE: 7 -->

# PDF p. 7

## Preface

Large language models have moved from research curiosity to production reality with remarkable speed. Organizations now routinely embed LLMs in customer service systems, content generation pipelines, decision support tools, and information extraction workflows. Yet this rapid adoption has outpaced our ability to systematically evaluate whether these systems actually work. This book addresses that gap. Unlike traditional software with deterministic outputs, LLM pipelines produce responses that are often subjective, context-dependent, and multifaceted. A response might be factually accurate yet inappropriate for the context. It might sound persuasive while conveying incorrect information. It might also address most but not all parts of the user's question. These ambiguities make evaluation fundamentally different from conventional software testing or even traditional machine learning validation. The challenge we tackle is straightforward to state but difficult to solve: How do you assess whether an LLM pipeline is performing adequately? How do you diagnose where it's failing? And how do you systematically improve it?

<!-- PDF_PAGE: 8 -->

# PDF p. 8

## What This Book Covers

This book introduces a practical framework for evaluating LLM pipelines: the Analyze-Measure-Improve lifecycle. This iterative approach helps you:

- Analyze your pipeline's behavior on representative data to identify failure modes
- Measure those failures quantitatively using automated evaluators
- Improve your system based on concrete evidence rather than guesswork

We cover the complete evaluation journey, from initial error analysis through production monitoring:

- Understanding the unique challenges of LLM evaluation (the "Three Gulfs" model)
- Systematic error analysis using qualitative coding techniques
- Collaborative evaluation practices for building shared understanding across teams
- Implementing automated evaluators, including LLM-asjudge approaches
- Evaluating specific architectures: multi-turn conversations, RAG systems, tool calling, and agentic systems
- Continuous integration and deployment for LLM pipelines

<!-- PDF_PAGE: 9 -->

# PDF p. 9

- Building interfaces for ongoing human review and error analysis
- Strategies for improvement: accuracy optimization, cost reduction, and model cascades

Each chapter combines conceptual frameworks with practical implementation details. You'll find code examples, real-world case studies, common pitfalls to avoid, and exercises to test your understanding.

The material is based on a live course we teach for engineers and product managers who build production AI systems. Scan this QR code to follow the link to the course:



## Who Should Read This Book

This book is written for engineers and technical product managers building software products with generative AI components. We assume you have:

- Familiarity with large language models and how they work

### Visual source notes

The preface QR code accompanies the references for the book; the original square is preserved as a crop.

[Original PDF p. 9 — figure-p0009-01 no Drive](https://drive.google.com/file/d/113Ryb265v3rebJhSBsChBsuB3zbSdOZ_/view?usp=drivesdk) `Imagens/evals-for-ai-engineers/figure-p0009-01.png`

<!-- PDF_PAGE: 10 -->

# PDF p. 10

- Experience building (or planning to build) applications that use LLM APIs
- A practical need to know whether your LLM pipeline is actually working

You don't need to be an expert in machine learning or statistics. While we include code examples and some mathematical notation, we always explain the underlying concepts. If you're not comfortable with code or math, focus on the high-level frameworks and practical patterns; you'll still gain tremendous value from understanding the evaluation process, forming the right mental models, and recognizing common pitfalls. Product managers will find particular value in the chapters on error analysis, collaborative evaluation, and the strategic framework for thinking about evaluation across the product lifecycle. Engineers will appreciate the detailed implementation guidance, code examples, and production

deployment strategies.

## A Note on the Pace of Change

Large language models change fast. By the time you read this, new models and tools will have come out. It helps to separate the parts of evaluation that last from the parts that move. The first part is a set of principles that hold across models and tools:

- Define what good output means for your use case.
- Break quality into specific dimensions you can observe.
- Build datasets that match real use.

<!-- PDF_PAGE: 11 -->

# PDF p. 11

- Analyze errors before you change the system.
- Measure each change against a baseline.
- Combine automated checks with human judgment.
- Close the loop from evaluation back to improvement.

This book teaches those principles, and they stay useful when the models underneath them change. The second part is the techniques that carry out those principles, and this part moves quickly:

- Using AI to help find and group errors
- Sampling traces for a person to label
- Writing and validating an LLM judge for a specific task
- Having an agent propose evaluation cases
- Deciding where a person reviews or overrides the system

These change as models and tooling improve. When we wrote this book, using AI to help find errors in a system was less reliable than it is now. That kind of gap is normal for a printed book. We expect the book to run six to twelve months behind current practice, and we plan to fold the advances that prove durable into later editions. We work on evals almost every day, and we keep our live course current as we meet new failure modes and tools. Check it out if you want to see how these ideas are being applied with current models and tools.

<!-- PDF_PAGE: 12 -->

# PDF p. 12

## What This Book Doesn't Cover

This book focuses exclusively on application-centric evaluation, or assessing whether your specific LLM pipeline works for your specific use case. We deliberately don't cover:

- General-purpose foundation model benchmarking (like MMLU, HellaSwag, or other academic benchmarks)
- Training or fine-tuning foundation models from scratch
- Comparative model selection based solely on benchmark performance

If you're trying to decide which foundation model to use, start by prototyping with your actual application and data, then use the techniques in this book to evaluate whether each model meets your requirements.

<!-- PDF_PAGE: 13 -->

# PDF p. 13

## How This Book Is Organized

The book follows a logical progression through the evaluation lifecycle:

Part I: Foundations (Chapters 1-2)

Establishes why LLM evaluation is uniquely challenging and introduces the core concepts you'll need

Part II: The Analyze Phase (Chapters 3-4)

Teaches systematic error analysis and collaborative evaluation practices for understanding what your pipeline is actually doing

Part III: The Measure Phase (Chapters 5-8)

Covers implementing automated evaluators and handling specific architectures like RAG, multi-turn conversations, and agentic systems

Part IV: Production and Improvement (Chapters 9-12)

Addresses continuous integration, monitoring, interfaces for ongoing review, and systematic improvement strategies

You can read the book linearly or jump to chapters relevant to your immediate needs. We strongly recommend reading Chapters 1-2 before diving into later sections; they establish the foundational framework that everything else builds upon.

<!-- PDF_PAGE: 14 -->

# PDF p. 14

## Conventions Used in This Book

The following typographical conventions are used in this book:

Italic

Indicates new terms, URLs, email addresses, filenames, and file extensions.

Constant width

Used for program listings, as well as within paragraphs to refer to program elements such as variable or function names, databases, data types, environment variables, statements, and keywords.

TIP

This element signifies a tip or suggestion.

NOTE

This element signifies a general note.

## WARNING

This element indicates a warning or caution.

## Example P-1.

This element indicates a text-based example we return to throughout the book.

<!-- PDF_PAGE: 15 -->

# PDF p. 15

## O'Reilly Online Learning

| NOTE                                                                                                                                    |
|-----------------------------------------------------------------------------------------------------------------------------------------|
| For more than 40 years, O'Reilly Media has provided technology and business training, knowledge, and insight to help companies succeed. |

Our unique network of experts and innovators share their knowledge and expertise through books, articles, and our online learning platform. O'Reilly's online learning platform gives you on-demand access to live training courses, indepth learning paths, interactive coding environments, and a vast collection of text and video from O'Reilly and 200+ other publishers. For more information, visit https://oreilly.com.

## How to Contact Us

Please address comments and questions concerning this book to the publisher: O'Reilly Media, Inc. 141 Stony Circle, Suite 195 Santa Rosa, CA 95401 800-889-8969 (in the United States or Canada) 707-827-7019 (international or local) 707-829-0104 (fax)

<!-- PDF_PAGE: 16 -->

# PDF p. 16

## support@oreilly.com https://oreilly.com/about/contact.html

We have a web page for this book with additional information. You can access this page at https://oreil.ly/evals-for-ai-eng. For news and information about our books and courses, visit https://oreilly.com. Find us on LinkedIn: https://linkedin.com/company/oreilly. Watch us on YouTube: https://youtube.com/oreillymedia.

## Acknowledgments

This book would not exist without the engineers and product managers who have participated in our course, and the companies we've partnered with through consulting engagements. Your real-world challenges, questions, feedback, and shared experiences have shaped every chapter. We're grateful to our technical reviewers Eugene Yan, Panos Alexopoulos, Bryan Bischof, Lorenzo T oni, Rudrendu Paul, Zsolt Szekeres, and Willis Vandevanter for their thorough feedback and for catching our mistakes. Thanks to our editor, Angela Rufino, at O'Reilly for believing in this project and for patience as we translated course materials into book form.

[OceanofPDF.com](https://oceanofpdf.com/)
