# Evals for AI Engineers — Original chapter and section index

- [Original English PDF no Drive](https://drive.google.com/file/d/1lrQtWQYQbnYSNNPmuL6XgHxCqvkaf9Kf/view?usp=drivesdk)
- [Full source by page](source/full-text.md)


## Cover, contents and preface

- [Complete original source](chapters/front-matter-source.md) · [PDF p. 1](pages/page-0001.md)–16

## I. Foundations

- [Complete original source](chapters/part-i-source.md) · [PDF p. 17](pages/page-0017.md)–17

## Introduction

- [Complete original source](chapters/ch01-source.md) · [PDF p. 18](pages/page-0018.md)–39
- [Chapter study guide](../chapters/ch01.md)
- What Is Evaluation? · [PDF p. 21](pages/page-0021.md)
- Evaluation Throughout the Lifecycle of an LLM · [PDF p. 22](pages/page-0022.md)
- Pretraining · [PDF p. 23](pages/page-0023.md)
- Post-training · [PDF p. 24](pages/page-0024.md)
- Application · [PDF p. 25](pages/page-0025.md)
- Evaluation in Applications · [PDF p. 25](pages/page-0025.md)
- The Three Gulfs of LLM Application Development · [PDF p. 26](pages/page-0026.md)
- The Gulf of Comprehension (Between the Developer and Data) · [PDF p. 29](pages/page-0029.md)
- The Gulf of Specification (Between the Developer and the LLM Agent) · [PDF p. 30](pages/page-0030.md)
- The Gulf of Generalization (Between the Data and the LLM Agent) · [PDF p. 31](pages/page-0031.md)
- Why LLM Agent Evaluation Is Challenging · [PDF p. 32](pages/page-0032.md)
- The LLM Evaluation Lifecycle: Bridging the Gulfs with Evaluation · [PDF p. 34](pages/page-0034.md)
- Analyze · [PDF p. 35](pages/page-0035.md)
- Measure · [PDF p. 36](pages/page-0036.md)
- Improve · [PDF p. 37](pages/page-0037.md)
- Putting It Together · [PDF p. 38](pages/page-0038.md)

## LLMs and Evaluation Basics

- [Complete original source](chapters/ch02-source.md) · [PDF p. 40](pages/page-0040.md)–66
- [Chapter study guide](../chapters/ch02.md)
- Components of LLM Agents · [PDF p. 41](pages/page-0041.md)
- Single LLM Call · [PDF p. 43](pages/page-0043.md)
- Conversations · [PDF p. 44](pages/page-0044.md)
- Retrieval · [PDF p. 46](pages/page-0046.md)
- Tools · [PDF p. 48](pages/page-0048.md)
- Agent Loops · [PDF p. 52](pages/page-0052.md)
- Fundamentals of Prompting · [PDF p. 54](pages/page-0054.md)
- Prompts for Single LLM Calls · [PDF p. 54](pages/page-0054.md)
- Retrieval Fundamentals · [PDF p. 57](pages/page-0057.md)
- Tools and Agents · [PDF p. 59](pages/page-0059.md)
- Evaluation Setups · [PDF p. 62](pages/page-0062.md)
- Absolute Evaluation · [PDF p. 62](pages/page-0062.md)
- Comparative Evaluation · [PDF p. 64](pages/page-0064.md)
- Putting It Together · [PDF p. 65](pages/page-0065.md)

## II. The Analyze Phase

- [Complete original source](chapters/part-ii-source.md) · [PDF p. 67](pages/page-0067.md)–67

## Error Analysis

- [Complete original source](chapters/ch03-source.md) · [PDF p. 68](pages/page-0068.md)–96
- [Chapter study guide](../chapters/ch03.md)
- Establishing Terminology · [PDF p. 73](pages/page-0073.md)
- Creating a Starting Dataset of Traces · [PDF p. 74](pages/page-0074.md)
- Defining Dimensions · [PDF p. 76](pages/page-0076.md)
- Generating Tuples and Queries · [PDF p. 77](pages/page-0077.md)
- Open Coding: Reading and Labeling Traces · [PDF p. 80](pages/page-0080.md)
- Axial Coding: Structuring Failure Modes · [PDF p. 85](pages/page-0085.md)
- Labeling Traces with Structured Failure Modes · [PDF p. 88](pages/page-0088.md)
- Iteration and Refinement · [PDF p. 91](pages/page-0091.md)
- Common Pitfalls · [PDF p. 93](pages/page-0093.md)
- Putting It Together · [PDF p. 95](pages/page-0095.md)

## Collaborative Evaluation Practices

- [Complete original source](chapters/ch04-source.md) · [PDF p. 97](pages/page-0097.md)–127
- [Chapter study guide](../chapters/ch04.md)
- When a Single Expert Is Enough · [PDF p. 98](pages/page-0098.md)
- A Collaborative Annotation Workflow · [PDF p. 100](pages/page-0100.md)
- Measuring Inter-Annotator Agreement · [PDF p. 105](pages/page-0105.md)
- Percent Agreement: Simple but Misleading · [PDF p. 105](pages/page-0105.md)
- Cohen’s Kappa: Adjusting for Chance · [PDF p. 106](pages/page-0106.md)
- Interpreting Kappa Scores · [PDF p. 108](pages/page-0108.md)
- Python Implementation · [PDF p. 110](pages/page-0110.md)
- When to Use Other Metrics · [PDF p. 111](pages/page-0111.md)
- More than two annotators · [PDF p. 111](pages/page-0111.md)
- Ordinal ratings · [PDF p. 112](pages/page-0112.md)
- Missing data · [PDF p. 113](pages/page-0113.md)
- Facilitating Alignment Sessions · [PDF p. 115](pages/page-0115.md)
- Preparing for the Session · [PDF p. 116](pages/page-0116.md)
- Running the Session · [PDF p. 118](pages/page-0118.md)
- Techniques for Improving the Rubric · [PDF p. 119](pages/page-0119.md)
- What to Avoid · [PDF p. 122](pages/page-0122.md)
- Escalation · [PDF p. 123](pages/page-0123.md)
- Save Everything · [PDF p. 123](pages/page-0123.md)
- Common Pitfalls · [PDF p. 124](pages/page-0124.md)
- Skipping Independent Annotation · [PDF p. 124](pages/page-0124.md)
- Starting with a Vague Rubric · [PDF p. 124](pages/page-0124.md)
- Using Only Percent Agreement · [PDF p. 125](pages/page-0125.md)
- Ignoring Temporal Drift · [PDF p. 125](pages/page-0125.md)
- Synthetic-Annotator Collusion · [PDF p. 126](pages/page-0126.md)
- Focusing on Past Labels Instead of Future Consistency · [PDF p. 126](pages/page-0126.md)
- Putting It Together · [PDF p. 126](pages/page-0126.md)

## III. The Measure Phase

- [Complete original source](chapters/part-iii-source.md) · [PDF p. 128](pages/page-0128.md)–128

## Implementing Automated Evaluators

- [Complete original source](chapters/ch05-source.md) · [PDF p. 129](pages/page-0129.md)–161
- [Chapter study guide](../chapters/ch05.md)
- Defining the Right Metrics (What to Measure) · [PDF p. 130](pages/page-0130.md)
- Implementing Metrics (How to Measure) · [PDF p. 134](pages/page-0134.md)
- Writing LLM-as-Judge Prompts · [PDF p. 137](pages/page-0137.md)
- Data Splits for Designing and Validating LLM-as-Judge · [PDF p. 140](pages/page-0140.md)
- Iterative Prompt Refinement for the LLM-as-Judge · [PDF p. 141](pages/page-0141.md)
- When to Stop Refining · [PDF p. 143](pages/page-0143.md)
- If Alignment Stalls · [PDF p. 143](pages/page-0143.md)
- Estimating True Success Rates with Imperfect Judges · [PDF p. 143](pages/page-0143.md)
- Step 1: Measure Judge Accuracy · [PDF p. 145](pages/page-0145.md)
- Step 2: Observe Raw Success Rate · [PDF p. 145](pages/page-0145.md)
- Step 3: Correct the Observed Success Rate · [PDF p. 145](pages/page-0145.md)
- Step 4: Quantify Uncertainty with a Bootstrap · [PDF p. 146](pages/page-0146.md)
- Python Code for Estimating Success Rates · [PDF p. 149](pages/page-0149.md)
- Optional: Group-wise Metrics for Evaluating Multiple Outputs · [PDF p. 156](pages/page-0156.md)
- Common Pitfalls · [PDF p. 158](pages/page-0158.md)
- Putting It Together · [PDF p. 159](pages/page-0159.md)

## Evaluating Multi-Turn Conversations

- [Complete original source](chapters/ch06-source.md) · [PDF p. 162](pages/page-0162.md)–177
- [Chapter study guide](../chapters/ch06.md)
- Evaluating at Different Levels · [PDF p. 163](pages/page-0163.md)
- Session Level · [PDF p. 164](pages/page-0164.md)
- Turn Level · [PDF p. 165](pages/page-0165.md)
- Conversational Coherence and Memory · [PDF p. 165](pages/page-0165.md)
- Practical Strategies for Multi-Turn Evaluation · [PDF p. 168](pages/page-0168.md)
- Collecting Traces · [PDF p. 169](pages/page-0169.md)
- Isolating Failures · [PDF p. 169](pages/page-0169.md)
- Operationalizing Session-Level Success · [PDF p. 171](pages/page-0171.md)
- User Simulators for Generating Test Conversations · [PDF p. 171](pages/page-0171.md)
- Stratifying by Conversation Length · [PDF p. 173](pages/page-0173.md)
- Perturbation Testing · [PDF p. 173](pages/page-0173.md)
- Automated Evaluation of Multi-Turn Traces · [PDF p. 175](pages/page-0175.md)
- Common Pitfalls · [PDF p. 175](pages/page-0175.md)
- Putting It Together · [PDF p. 176](pages/page-0176.md)

## Evaluating Retrieval-Augmented Generation

- [Complete original source](chapters/ch07-source.md) · [PDF p. 178](pages/page-0178.md)–199
- [Chapter study guide](../chapters/ch07.md)
- Overview · [PDF p. 179](pages/page-0179.md)
- Synthetically Generating Query-Answer Pairs · [PDF p. 182](pages/page-0182.md)
- Creating Harder Synthetic Queries · [PDF p. 184](pages/page-0184.md)
- Filtering Synthetic Questions · [PDF p. 185](pages/page-0185.md)
- Metrics for Retrieval Quality · [PDF p. 186](pages/page-0186.md)
- Precision@k and Recall@k · [PDF p. 186](pages/page-0186.md)
- Mean Reciprocal Rank · [PDF p. 188](pages/page-0188.md)
- Normalized Discounted Cumulative Gain (NDCG@k) · [PDF p. 189](pages/page-0189.md)
- Evaluating and Optimizing Chunking Strategies · [PDF p. 192](pages/page-0192.md)
- Tuning Chunk Size and Overlap · [PDF p. 193](pages/page-0193.md)
- Other Chunking Approaches · [PDF p. 194](pages/page-0194.md)
- Evaluating Generation Quality · [PDF p. 195](pages/page-0195.md)
- Common Pitfalls · [PDF p. 197](pages/page-0197.md)
- Putting It Together · [PDF p. 198](pages/page-0198.md)

## Evaluating Tool Use and Complex Agents

- [Complete original source](chapters/ch08-source.md) · [PDF p. 200](pages/page-0200.md)–223
- [Chapter study guide](../chapters/ch08.md)
- The Spectrum of Agency · [PDF p. 203](pages/page-0203.md)
- Evaluating Tool Calls · [PDF p. 204](pages/page-0204.md)
- Stage 1: Tool Selection · [PDF p. 205](pages/page-0205.md)
- Stage 2: Argument Generation · [PDF p. 206](pages/page-0206.md)
- Stage 3: Tool Execution · [PDF p. 207](pages/page-0207.md)
- Stage 4: Output Handling · [PDF p. 208](pages/page-0208.md)
- Why Evaluate Each Stage Separately · [PDF p. 209](pages/page-0209.md)
- Debugging Multi-Step Traces · [PDF p. 211](pages/page-0211.md)
- Traceability · [PDF p. 211](pages/page-0211.md)
- From Traces to Systemic Patterns · [PDF p. 212](pages/page-0212.md)
- The Transition Failure Heatmap · [PDF p. 213](pages/page-0213.md)
- Investigating Hotspots · [PDF p. 215](pages/page-0215.md)
- Evolving the Heatmap over Time · [PDF p. 215](pages/page-0215.md)
- Handling Complex Input Data · [PDF p. 216](pages/page-0216.md)
- Images · [PDF p. 216](pages/page-0216.md)
- Long Documents · [PDF p. 217](pages/page-0217.md)
- PDF Documents · [PDF p. 219](pages/page-0219.md)
- Adversarial and Security Evaluation · [PDF p. 220](pages/page-0220.md)
- Common Pitfalls · [PDF p. 221](pages/page-0221.md)
- Putting It Together · [PDF p. 222](pages/page-0222.md)

## IV. Production and Improvement

- [Complete original source](chapters/part-iv-source.md) · [PDF p. 224](pages/page-0224.md)–224

## Continuous Integration and Deployment for LLM Agents

- [Complete original source](chapters/ch09-source.md) · [PDF p. 225](pages/page-0225.md)–247
- [Chapter study guide](../chapters/ch09.md)
- CI: Building a Safety Net Against Regressions · [PDF p. 231](pages/page-0231.md)
- Common Mistakes with CI · [PDF p. 234](pages/page-0234.md)
- Revisiting Prompts When Models Improve · [PDF p. 235](pages/page-0235.md)
- CD and Online Monitoring · [PDF p. 237](pages/page-0237.md)
- Observability · [PDF p. 238](pages/page-0238.md)
- Running Automated Evaluators in Production · [PDF p. 239](pages/page-0239.md)
- Guardrails · [PDF p. 239](pages/page-0239.md)
- Judge Drift · [PDF p. 242](pages/page-0242.md)
- The Continuous Improvement Flywheel · [PDF p. 243](pages/page-0243.md)
- Common Pitfalls · [PDF p. 245](pages/page-0245.md)
- Putting It Together · [PDF p. 246](pages/page-0246.md)

## Interfaces for Human Review

- [Complete original source](chapters/ch10-source.md) · [PDF p. 248](pages/page-0248.md)–276
- [Chapter study guide](../chapters/ch10.md)
- The Case for Custom Review Interfaces · [PDF p. 249](pages/page-0249.md)
- Essential Interface Elements · [PDF p. 252](pages/page-0252.md)
- Features That Improve Review Speed and Quality · [PDF p. 252](pages/page-0252.md)
- Case Study: EvalGen · [PDF p. 255](pages/page-0255.md)
- Selecting Traces for Human Review · [PDF p. 256](pages/page-0256.md)
- Random Sampling · [PDF p. 256](pages/page-0256.md)
- Uncertainty Sampling · [PDF p. 257](pages/page-0257.md)
- Failure-Driven Sampling · [PDF p. 258](pages/page-0258.md)
- Navigating Trace Groups and Discovering Patterns · [PDF p. 259](pages/page-0259.md)
- Clustering · [PDF p. 259](pages/page-0259.md)
- Search and Similarity Tools · [PDF p. 260](pages/page-0260.md)
- Integrating Human Review into Engineering Workflows · [PDF p. 260](pages/page-0260.md)
- Example Walkthrough: Reviewing Real Estate Assistant Emails · [PDF p. 262](pages/page-0262.md)
- Starting with a Spreadsheet · [PDF p. 262](pages/page-0262.md)
- A Simple Custom UI · [PDF p. 263](pages/page-0263.md)
- An Advanced Review Interface · [PDF p. 265](pages/page-0265.md)
- Case Study: DocWrangler for Prompt Refinement · [PDF p. 270](pages/page-0270.md)
- Common Pitfalls · [PDF p. 275](pages/page-0275.md)
- Putting It Together · [PDF p. 276](pages/page-0276.md)

## Data Analysis for Traces

- [Complete original source](chapters/ch11-source.md) · [PDF p. 277](pages/page-0277.md)–286
- [Chapter study guide](../chapters/ch11.md)
- Clustering · [PDF p. 278](pages/page-0278.md)
- Beyond Clustering · [PDF p. 279](pages/page-0279.md)
- From Clusters to Confirmed Hypotheses · [PDF p. 281](pages/page-0281.md)
- Semantic Search to Find Related Traces · [PDF p. 281](pages/page-0281.md)
- Using AI Coding Assistants · [PDF p. 283](pages/page-0283.md)
- Common Pitfalls · [PDF p. 285](pages/page-0285.md)
- Putting It Together · [PDF p. 285](pages/page-0285.md)

## Improving LLM Agents

- [Complete original source](chapters/ch12-source.md) · [PDF p. 287](pages/page-0287.md)–316
- [Chapter study guide](../chapters/ch12.md)
- Low Effort: Prompt Refinement · [PDF p. 288](pages/page-0288.md)
- Medium Effort: Changing How the Agent Works · [PDF p. 290](pages/page-0290.md)
- High Effort: Model-Level Changes · [PDF p. 293](pages/page-0293.md)
- Cost Optimization · [PDF p. 295](pages/page-0295.md)
- Match Model Size to Task Complexity · [PDF p. 295](pages/page-0295.md)
- Cut Token Usage · [PDF p. 295](pages/page-0295.md)
- Make Prompts Cache-Friendly · [PDF p. 296](pages/page-0296.md)
- Batching · [PDF p. 299](pages/page-0299.md)
- Distillation · [PDF p. 299](pages/page-0299.md)
- Model Cascades · [PDF p. 300](pages/page-0300.md)
- Approach 1: Logprobs for classification tasks · [PDF p. 303](pages/page-0303.md)
- Approach 2: Verbalized confidence for open-ended tasks (use with caution) · [PDF p. 305](pages/page-0305.md)
- Tuning the cascade threshold · [PDF p. 307](pages/page-0307.md)
- Routing · [PDF p. 310](pages/page-0310.md)
- Closing: The Lifecycle Continues · [PDF p. 311](pages/page-0311.md)
- Choosing an Improvement Strategy · [PDF p. 312](pages/page-0312.md)
- Next Steps · [PDF p. 314](pages/page-0314.md)

## Bibliography

- [Complete original source](chapters/bibliography-source.md) · [PDF p. 317](pages/page-0317.md)–336

## Index

- [Complete original source](chapters/index-source.md) · [PDF p. 337](pages/page-0337.md)–387
