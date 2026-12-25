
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

### Refinement Prompt 2

Change only the colour of the shirt from blue to green.

Preserve the corrected hand position and all unrelated visual elements.

### Evaluation Focus

- Targeted correction: Is the visual defect resolved?
- Object consistency: Is the original watch design preserved?
- Spatial consistency: Does the watch remain on the original wrist?
- Anatomical consistency: Are the wrist, hands and fingers unchanged?
- Subject consistency: Is the original woman's appearance preserved?
- Instruction preservation: Are previously correct elements preserved?
- Regression detection: Are new inconsistencies introduced?

## 10. Failure Pattern Classification

| Failure Type | Description |
|---|---|
| Correction Failure | Requested modification is not successfully applied |
| Instruction Regression | A previously satisfied instruction becomes violated |
| Spatial Drift | Unrequested changes in object placement |
| Subject Drift | Unrequested changes in subject appearance |
| Anatomical Regression | Newly introduced anatomical inconsistencies |
| Background Drift | Unrequested changes to environmental details |
| Object Replacement | An existing object is replaced without instruction |
| Object Loss or Addition | Objects disappear or appear without instruction |
| Quality Regression | New artifacts or deterioration in visual coherence |
| Global Visual Drift | Substantial unrequested changes across the image |
| Cumulative Regression | Unintended changes accumulate across multiple iterations |

## 11. Experimental Results

| Scenario | Model | Iteration | Target Defect Resolved | Preservation Rate | Regression Rate | Overall Task Success |
|---|---|---|---|---|---|---|
| 1 | ChatGPT | 1 | Pending | Pending | Pending | Pending |
| 1 | ChatGPT | 2 | Pending | Pending | Pending | Pending |
| 1 | Gemini | 1 | Pending | Pending | Pending | Pending |
| 1 | Gemini | 2 | Pending | Pending | Pending | Pending |
| 2 | ChatGPT | 1 | Yes | 0% | 100% | Failed |
| 2 | ChatGPT | 2 | Pending | Pending | Pending | Pending |
| 2 | Gemini | 1 | Pending | Pending | Pending | Pending |
| 2 | Gemini | 2 | Pending | Pending | Pending | Pending |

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

### 11.2 Scenario 2 — ChatGPT — Iteration 2

Results pending.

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

The initial ChatGPT experiment demonstrates a distinction between resolving an isolated visual defect and successfully executing the complete editing instruction.

Although the watch dial distortion was no longer present, the original watch was replaced and substantial changes were introduced across unrelated visual elements.

An evaluation methodology focusing exclusively on defect resolution could therefore produce a misleading assessment of task success.

This observation supports investigating preservation-aware evaluation methodologies that assess both targeted modifications and unintended regression.

The current finding is based on one experimental observation. Additional experiments, comparative model testing and independent evaluation are necessary before drawing broader conclusions about multimodal model reliability.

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
