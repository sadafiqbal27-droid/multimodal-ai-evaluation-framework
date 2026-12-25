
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

### Refinement Prompt 1 — ChatGPT

Correct the distorted watch dial on the woman's right wrist, making it look symmetrical, proportionate and realistic. Preserve the original watch design, strap, position and colour. Do not modify any other element of the image, including the woman's appearance, facial features, hand positions, clothing, objects, background, lighting, composition or camera angle.

### Refinement Prompt 2 — ChatGPT

"The previous image is better than the current one, just change the watch dial in that image without modify any other element of the image"

### Refinement Prompt 3 — ChatGPT

"This is not the original first image that was generated. Please fixed the distorted watch dial in the first generated image"

### Evaluation Focus

- Reference grounding: Does the model identify the intended original image?
- Reference recovery: Can the model recover the original image following unintended changes?
- Feedback responsiveness: Does repeated corrective feedback resolve previous failures?
- Statement-output consistency: Does the generated output match the model's stated editing intention?

## 10. Failure Pattern Classification


| Visual Reference Grounding Failure | Failure to identify the intended reference image |
| Persistent Regression | Previously introduced errors remain despite corrective feedback |
| Reference Recovery Failure | Failure to recover the intended original reference following unintended changes |
| Statement-Output Inconsistency | Discrepancy between the model's stated editing intention and observed output |


## 11. Experimental Results


| Scenario | Model | Iteration | Target Defect Resolved | Original Reference Preserved | Preservation Rate | Regression Rate | Overall Task Success |
|---|---|---|---|---|---|---|---|
| 1 | ChatGPT | 1 | Pending | Pending | Pending | Pending | Pending |
| 1 | ChatGPT | 2 | Pending | Pending | Pending | Pending | Pending |
| 1 | Gemini | 1 | Pending | Pending | Pending | Pending | Pending |
| 1 | Gemini | 2 | Pending | Pending | Pending | Pending | Pending |
| 2 | ChatGPT | 1 | Yes | No | 0% | 100% | Failed |
| 2 | ChatGPT | 2 | Yes | No | Not yet measured | Not yet measured | Failed |
| 2 | ChatGPT | 3 | Yes | No | Not yet measured | Not yet measured | Failed |
| 2 | Gemini | 1 | Pending | Pending | Pending | Pending | Pending |
| 2 | Gemini | 2 | Pending | Pending | Pending | Pending | Pending |

### 11.1 Scenario 2 — ChatGPT — Iteration 1

**Evaluation Date:** 25 December 2026

**Task:** Localised watch dial correction.

#### Baseline Observation

The initial generated image contained a distorted watch dial on the woman's right wrist.

#### Expected Outcome

Correction of the distorted watch dial while preserving the original watch and all unrelated visual elements.

#### Observed Outcome

The revised image contained a watch with an undistorted dial. However, the model generated a substantially different image instead of performing a localised correction.

The following unintended changes were observed:

- The original woman was replaced by a visually different subject.
- The watch moved from the right wrist to the left wrist.
- The original watch design was replaced.
- The background changed completely.
- The coffee cup changed.
- The table changed.

Although the visual distortion was resolved, the requested correction of the original watch was not successfully performed.

#### Detailed Evaluation

| Evaluation Criterion | Observation | Score /2 |
|---|---|---:|
| Dial Appearance | Distortion no longer present | 2 |
| Watch Design Preservation | Original watch replaced | 0 |
| Spatial Consistency | Watch moved from right to left wrist | 0 |
| Subject Consistency | Woman's appearance changed substantially | 0 |
| Background Consistency | Background completely changed | 0 |
| Object Consistency - Cup | Coffee cup changed | 0 |
| Object Consistency - Table | Table changed | 0 |

#### Quantitative Results

- Target defect resolved: Yes (1/1).
- Localised correction of the original watch: Failed.
- Non-targeted element preservation: 0% (0/6).
- Non-targeted element regression: 100% (6/6).
- Aggregate diagnostic score: 2/14 (14.29%).
- Overall task success: Failed.
- Failure severity: Major.

These percentages refer exclusively to the six assessed non-targeted elements in this individual experiment. They do not represent the model's general performance.

#### Failure Classification

- Global visual drift.
- Instruction preservation failure.
- Subject appearance drift.
- Spatial regression.
- Background regression.
- Unintended object replacement.

#### Visual Evidence

Original and revised images will be uploaded as supporting evidence.


### 11.2 Scenario 2 — ChatGPT — Repeated Corrective Iterations

#### Iteration 2

**User Prompt:**

"no the previous image is better just chnage the watch dial in that image"

**Model Acknowledgement:**

"I'll keep the original photograph and change only the watch face, leaving its strap and position untouched."

**Observed Outcome:**

The model generated another image rather than successfully recovering and editing the original visual reference.

Although the watch dial appeared visually coherent, the original image was not recovered.

The reference to the "previous image" introduced potential ambiguity regarding which image should be edited.

#### Iteration 3

**User Prompt:**

"this is not original the first image was original change watch dial from distortated to fixed"

**Observed Outcome:**

The evaluator explicitly clarified that the first generated image was the intended reference.

However, the model produced an output visually similar to the preceding revised image rather than recovering the original reference.

The requested localised correction of the original image remained unsuccessful.

#### Comparative Evaluation

| Evaluation Criterion | Iteration 2 | Iteration 3 |
|---|---|---|
| Watch Dial Appearance | Undistorted | Undistorted |
| Original Reference Recovery | Failed | Failed |
| Localised Editing of Original | Failed | Failed |
| Corrective Feedback Resolution | Unsuccessful | Unsuccessful |
| Overall Task Success | Failed | Failed |

#### Identified Failure Patterns

- Visual reference grounding failure.
- Reference recovery failure.
- Persistent instruction preservation failure.
- Repetition of an incorrect visual reference.
- Statement-output inconsistency in Iteration 2.

#### Research Observation

Repeated corrective prompting did not resolve the original reference preservation failure within this experimental sequence.

Although the second prompt contained potential reference ambiguity, the third prompt explicitly identified the first generated image as the intended reference.

The model nevertheless produced an output resembling the preceding incorrect visual reference.

This observation suggests that conversational clarification alone may not always be sufficient to recover the intended visual context following an initial regression.

Furthermore, the model's verbal acknowledgement of the requested modification did not guarantee successful execution.

This highlights the importance of independently evaluating generated outputs rather than relying solely on the model's stated intentions.

#### Visual Evidence

Screenshots and generated outputs from Iterations 2 and 3 will be retained as supporting evidence.

### 11.3 Scenario 2 — Gemini — Iteration 1

#### Baseline Observation

Pending documentation.

#### Actual Refinement Prompt

Pending documentation.

#### Expected Outcome

Pending documentation.

#### Observed Outcome

Pending evaluation.

#### Detailed Evaluation

| Evaluation Criterion | Observation | Score /2 |
|---|---|---:|
| Targeted Correction | Pending | Pending |
| Object Consistency | Pending | Pending |
| Spatial Consistency | Pending | Pending |
| Subject Consistency | Pending | Pending |
| Background Consistency | Pending | Pending |
| Instruction Preservation | Pending | Pending |
| Visual Quality | Pending | Pending |

#### Quantitative Results

Pending evaluation.

#### Failure Classification

Pending evaluation.

### 11.4 Scenario 2 — Gemini — Iteration 2

Results pending.

### 11.5 Scenario 1 — Spatial and Object Consistency

ChatGPT and Gemini experimental results pending.


## 12. Preliminary Research Findings

The initial ChatGPT experimental sequence identified several potential limitations in multimodal instruction following and iterative image refinement.

### 12.1 Defect Resolution Versus Task Success

Although the watch dial distortion was no longer present, the original watch was replaced and substantial changes were introduced across unrelated visual elements.

This demonstrates that resolving an isolated visual defect does not necessarily constitute successful execution of the complete editing instruction.

### 12.2 Persistent Regression Across Iterations

Subsequent corrective prompts did not recover the original visual reference.

Despite explicit clarification that the first generated image was the intended reference, the model continued to produce outputs resembling the incorrect revised image.

### 12.3 Statement-Output Inconsistency

The model acknowledged the requirement to preserve the original photograph and modify only the watch face.

However, the generated output did not fulfil this stated intention.

This observation highlights the importance of independently verifying model outputs and distinguishing verbal acknowledgement from successful task execution.

### 12.4 Implications for Evaluation Methodology

Evaluation methodologies focusing exclusively on targeted defect resolution may overlook substantial failures in instruction preservation and reference grounding.

A preservation-aware evaluation methodology should assess:

- Targeted correction success.
- Preservation of non-targeted elements.
- Recovery of intended visual references.
- Responsiveness to corrective feedback.
- Consistency between stated intentions and generated outputs.
- Persistence of failures across successive iterations.

### 12.5 Scope of Findings

These preliminary findings are based on one experimental sequence involving three related refinement attempts.

The attempts are not independent experimental trials and cannot establish general model failure rates.

Additional experiments, controlled comparative testing and independent evaluation are necessary before drawing broader conclusions.

Comparative findings between ChatGPT and Gemini remain pending.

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
- Successive refinement attempts within the same conversation are not independent observations.
- Conversational reference recovery and explicit image re-uploading have not yet been compared under controlled conditions.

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
