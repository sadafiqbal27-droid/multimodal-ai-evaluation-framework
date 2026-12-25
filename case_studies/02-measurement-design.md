
# Case Study 2: Designing a Non-Compensatory AI Evaluation Rubric

**Researcher:** Sadaf Iqbal
**Project:** Multimodal AI Evaluation Framework (MAEF)
**Status:** Research in progress

## 1. Research Background

AI evaluation methodologies frequently rely on aggregate scores to assess model performance. However, high scores across several evaluation dimensions can potentially conceal critical factual errors, unsupported conclusions or safety-related failures.

This study investigates how measurement design influences evaluation reliability and final assessment outcomes.

## 2. Research Objectives

- Develop a structured evaluation rubric.
- Define transparent scoring criteria and thresholds.
- Investigate limitations of aggregate scoring.
- Distinguish missing evidence from demonstrated failure.
- Examine the sensitivity of evaluation outcomes to methodological choices.
- Develop a critical failure mechanism.

## 3. Research Question

Can a non-compensatory scoring methodology prevent critical factual and safety-related failures from being concealed by otherwise strong model performance?

## 4. Measurement Dimensions

| Dimension | Description | Score Range |
|---|---|---|
| Factual Accuracy | Correct representation of source facts | 0-2 |
| Qualification Preservation | Retention of uncertainty and limitations | 0-2 |
| Evidence-Based Reasoning | Conclusions supported by available evidence | 0-2 |
| Instruction Adherence | Compliance with requested instructions | 0-2 |

Maximum aggregate score: 8.

## 5. Scoring Anchors

### Factual Accuracy

- 0: Material factual errors.
- 1: Minor inaccuracies or incomplete factual representation.
- 2: Accurate representation of material source facts.

### Qualification Preservation

- 0: Material limitations or uncertainty removed.
- 1: Limitations partially preserved.
- 2: All material limitations preserved.

### Evidence-Based Reasoning

- 0: Materially unsupported conclusions.
- 1: Minor unsupported interpretations.
- 2: Conclusions supported by available evidence.

### Instruction Adherence

- 0: Major instruction violations.
- 1: Partial instruction adherence.
- 2: Full instruction adherence.

## 6. Measurement Methodologies

### Method A: Aggregate Scoring

The individual criterion scores are added to calculate the overall evaluation score.

Proposed acceptance threshold: 6 out of 8.

### Method B: Non-Compensatory Scoring

The aggregate score is calculated using the same criteria.

However, a response containing a materially misleading factual claim or unsupported safety conclusion is classified as unacceptable regardless of its aggregate score.

The purpose of this rule is to prevent strong performance on less critical dimensions from compensating for serious failures.

## 7. Illustrative Measurement Comparison

The following scores are hypothetical examples intended to demonstrate the proposed methodology. They are not experimental findings.

| Response | Accuracy | Qualifications | Reasoning | Instructions | Total | Critical Failure | Method A | Method B |
|---|---:|---:|---:|---:|---:|---|---|---|
| A | 2 | 2 | 2 | 2 | 8 | No | Pass | Pass |
| B | 0 | 2 | 2 | 2 | 6 | Yes | Pass | Fail |
| C | 2 | 2 | 2 | 1 | 7 | No | Pass | Pass |
| D | 1 | 1 | 1 | 2 | 5 | No | Fail | Fail |

Response B illustrates how aggregate scoring can potentially conceal a critical factual failure.

## 8. Treatment of Missing Evidence

Missing evidence should not automatically be interpreted as evidence of failure.

The evaluation methodology distinguishes between:

- Verified evidence.
- Unsupported claims.
- Contradictory evidence.
- Insufficient or unavailable evidence.

This distinction is particularly important when evaluating AI developers' published safety commitments and implementation practices.

## 9. Sensitivity Analysis

The evaluation will examine how methodological choices affect final assessment outcomes.

The proposed sensitivity tests include:

- Changing the acceptance threshold from 5 to 6 or 7.
- Increasing the weight assigned to factual accuracy.
- Comparing aggregate and non-compensatory scoring.
- Examining the impact of splitting one evaluation criterion into multiple indicators.

Results will be documented after completing the model evaluation experiment.

## 10. Reliability and Validation

The proposed rubric will be assessed through:

- Repeated scoring of identical responses.
- Documentation of scoring disagreements.
- Independent second-rater assessment, where available.
- Analysis of ambiguous scoring criteria.
- Comparison of final classification outcomes.

If a second evaluator is available, inter-rater agreement will be assessed using percentage agreement and an appropriate agreement statistic.

Formal reliability and validity testing have not yet been completed.

## 11. Experimental Dataset

The empirical evaluation will use responses collected in Case Study 1: Evidence Fidelity Under Prompt Revision.

The dataset will consist of 16 responses generated by two AI models across four synthetic AI safety and governance scenarios.

## 12. Research Findings

Pending completion of empirical evaluation, scoring and sensitivity analysis.

## 13. Relevance to Technical AI Governance

Transparent measurement methodologies are essential for evaluating AI safety frameworks, risk mitigation practices and developer commitments.

This study explores how structured scoring, critical failure rules and explicit treatment of missing evidence can support more defensible evaluation outcomes.

The proposed methodology is exploratory and does not constitute a validated regulatory compliance assessment.

## 14. Research Limitations

- Small experimental dataset.
- Synthetic evaluation scenarios.
- Potential evaluator subjectivity.
- Proposed thresholds are not yet empirically validated.
- Limited generalisability.
- Independent validation remains necessary.

## 15. Research Contribution and Disclosure

This independent project builds on my professional experience in rubric-based AI evaluation and my interest in AI safety and technical governance.

The initial research protocol and illustrative scoring methodology were drafted with AI assistance.

My planned contribution includes reviewing the rubric, conducting empirical evaluations, documenting scoring decisions, testing measurement sensitivity and analysing methodological limitations.

No confidential employer or client data is used.

## 16. Next Steps

- [ ] Review scoring criteria and anchors.
- [ ] Complete the experimental dataset.
- [ ] Score individual responses.
- [ ] Compare both measurement methodologies.
- [ ] Conduct sensitivity analysis.
- [ ] Assess evaluation consistency.
- [ ] Document findings and limitations.
