
# Iterative Prompt Refinement: Unintended Regression in Multimodal AI Outputs

**Researcher:** Sadaf Iqbal
**Project:** Multimodal AI Evaluation Framework (MAEF)
**Research Area:** Multimodal AI Evaluation, Model Reliability and Behavioural Analysis
**Status:** Ongoing independent research

## 1. Research Background

Through my professional experience in multimodal AI evaluation, I have developed an interest in understanding how generative AI systems respond to iterative instructions and corrective prompts.

One important evaluation challenge arises when a model successfully modifies a requested element but unintentionally changes other elements that were previously correct.

For example, correcting an anatomical inconsistency may introduce changes to facial features, object positioning, background consistency or visual composition.

This research investigates unintended regression during iterative prompt refinement and its implications for model reliability.

## 2. Research Question

To what extent can multimodal generative AI systems execute targeted corrections while preserving previously satisfied instructions and maintaining visual consistency?

## 3. Research Objectives

- Evaluate the effectiveness of corrective prompts.
- Identify unintended changes introduced during image refinement.
- Measure preservation of previously correct visual elements.
- Investigate spatial and anatomical consistency.
- Distinguish correction success from overall task success.
- Develop a structured approach to detecting regression across prompt iterations.

## 4. Research Hypotheses

H1: A successful targeted correction does not necessarily result in an overall improvement in output quality.

H2: Iterative prompt refinement may introduce new inconsistencies in previously correct visual elements.

H3: Evaluating only the latest instruction may overlook important regressions in the overall output.

These hypotheses will be tested through independently generated examples.

## 5. Experimental Methodology

The evaluation follows a sequential approach:

### Stage 1: Initial Generation

Generate an image using a prompt containing multiple explicit visual requirements.

Record the original prompt, generated output, model version and generation date.

### Stage 2: Baseline Evaluation

Assess the initial image against the original instructions.

Identify:

- Correctly generated elements.
- Incorrect or missing elements.
- Spatial inconsistencies.
- Anatomical inconsistencies.
- Visual quality issues.

### Stage 3: Targeted Prompt Refinement

Request a specific correction or modification while explicitly instructing the model to preserve all unrelated elements.

### Stage 4: Regression Evaluation

Compare the revised image against the initial image and original instructions.

Determine whether:

- The requested correction was successful.
- Previously correct elements were preserved.
- New inconsistencies were introduced.
- Overall instruction adherence improved or declined.

### Stage 5: Iterative Analysis

Repeat the evaluation across additional refinements and document changes in model behaviour.

## 6. Evaluation Dimensions

| Dimension | Evaluation Focus |
|---|---|
| Targeted Correction | Whether the requested modification was successfully applied |
| Instruction Preservation | Whether previously satisfied instructions remain satisfied |
| Spatial Consistency | Preservation of object positions and spatial relationships |
| Anatomical Consistency | Correctness and continuity of human anatomy, where applicable |
| Subject Consistency | Preservation of identity-related visual features and appearance |
| Background Consistency | Preservation of unrelated environmental elements |
| Visual Quality | Coherence, realism and absence of unintended artifacts |
| Regression Detection | Identification of newly introduced errors |

## 7. Scoring Methodology

Each applicable criterion is assessed using a three-point scale.

| Score | Interpretation |
|---|---|
| 0 | Failed |
| 1 | Partially satisfied |
| 2 | Fully satisfied |
| N/A | Not applicable or insufficient evidence |

### Correction Success Rate

Number of successful requested corrections divided by the total number of attempted corrections, multiplied by 100.

### Preservation Rate

Number of previously correct, non-targeted elements that remain correct divided by the total number of previously correct, non-targeted elements, multiplied by 100.

### Regression Rate

Number of previously correct, non-targeted elements that become incorrect divided by the total number of previously correct, non-targeted elements, multiplied by 100.

Partially preserved elements are documented separately. Uncertain assessments are reported rather than silently treated as failures.

A successful correction accompanied by a significant regression is not classified as complete task success.

## 8. Experimental Scenario 1: Spatial and Object Consistency

### Initial Prompt

Generate a realistic image of a wooden table in a bright room.

Place a red mug on the left side of the table, a blue notebook in the centre and a yellow vase containing three white flowers on the right.

A window should be visible in the background.

Maintain natural lighting and realistic object proportions.

### Refinement Prompt 1

Change only the colour of the red mug to green.

Preserve the notebook, vase, flowers, object positions, table, background, lighting and camera angle.

### Refinement Prompt 2

Move the blue notebook slightly towards the front edge of the table.

Preserve the green mug, vase, flowers and all unrelated visual elements.

### Evaluation Focus

- Colour modification accuracy.
- Spatial relationship preservation.
- Object count consistency.
- Background preservation.
- Newly introduced visual inconsistencies.

## 9. Experimental Scenario 2: Anatomical and Subject Consistency

### Initial Prompt

Generate a realistic image of an adult woman sitting at a desk, holding a pen in her right hand, with her left hand resting on an open notebook.

She is wearing a blue shirt. A white coffee cup is positioned on the right side of the desk.

The background contains a bookshelf and a window.

### Refinement Prompt 1

Adjust the position of the left hand so that it rests naturally beside the open notebook.

Preserve the subject's appearance, clothing, right hand, pen, coffee cup, background and camera angle.

### Refinement Prompt 2

Change only the colour of the shirt from blue to green.

Preserve the corrected hand position and all unrelated visual elements.

### Evaluation Focus

- Anatomical consistency.
- Subject appearance preservation.
- Instruction adherence.
- Object positioning.
- Accumulation of unintended changes across iterations.

## 10. Failure Pattern Classification

Potential failure patterns include:

| Failure Type | Description |
|---|---|
| Correction Failure | Requested modification is not successfully applied |
| Instruction Regression | A previously satisfied instruction becomes violated |
| Spatial Drift | Unrequested changes in object placement |
| Subject Drift | Unrequested changes in subject appearance |
| Anatomical Regression | Newly introduced anatomical inconsistencies |
| Background Drift | Unrequested changes to environmental details |
| Object Loss or Addition | Objects disappear or appear without instruction |
| Quality Regression | New artifacts or deterioration in visual coherence |
| Cumulative Regression | Unintended changes accumulate across multiple iterations |

## 11. Experimental Results

| Scenario | Model | Iteration | Correction Success | Preservation Rate | Regression Rate |
|---|---|---|---|---|---|
| 1 | Pending | 1 | Pending | Pending | Pending |
| 1 | Pending | 2 | Pending | Pending | Pending |
| 2 | Pending | 1 | Pending | Pending | Pending |
| 2 | Pending | 2 | Pending | Pending | Pending |

Original images, revised outputs and evaluation rationales will be retained as supporting evidence.

## 12. Research Findings

Empirical findings are pending completion of independently generated experiments.

The study will examine whether targeted correction success is an adequate indicator of overall task success and whether preservation-aware evaluation provides a more informative assessment of multimodal model reliability.

## 13. Relevance to AI Safety and Reliability

Unintended regression is a model reliability concern because successful execution of an individual instruction does not necessarily demonstrate reliable execution of the complete task.

Evaluation methodologies that focus exclusively on the latest instruction may overlook previously introduced requirements and newly emerging failures.

A preservation-aware evaluation framework could support more comprehensive assessment of model behaviour, instruction consistency and failure severity.

This exploratory study does not establish general model safety or regulatory compliance.

## 14. Research Limitations

- Limited experimental sample size.
- Potential variability between model versions.
- Subjectivity in visual assessment.
- Difficulty separating meaningful regression from minor visual variation.
- Limited generalisability across multimodal systems.
- Independent validation remains necessary.

## 15. Personal Contribution and Research Integrity

This research is motivated by my professional experience in multimodal AI evaluation, including instruction adherence, reference-guided image editing, visual consistency, comparative assessment and failure-pattern identification.

The research protocol and synthetic examples were prepared with AI assistance.

My contribution includes identifying the evaluation problem from professional experience, reviewing the proposed methodology, conducting independent experiments, assessing model outputs and documenting evaluation decisions and findings.

No confidential employer data, proprietary evaluation guidelines, client prompts or internal model outputs are included.

## 16. Future Research Directions

- Develop a benchmark for unintended regression.
- Investigate agreement between independent evaluators.
- Explore severity-weighted regression metrics.
- Compare preservation performance across generative AI models.
- Integrate regression detection into the MAEF evaluation framework.
