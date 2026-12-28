# Novartis Breast Cancer Progression Modeling

> **Hackathon research project — work in progress.** This repository contains a
> clinical tabular dataset and an initial project structure. The analysis and
> modeling code, dependency manifests, and notebooks are currently empty; no
> model results are available yet.

## Abstract

This project is intended to explore prediction of breast cancer progression
from patient-level clinical and longitudinal study data. The supplied training
table contains 1,146 records and includes `PROGRESS` and `PROGRESSDAY` outcome
fields; the test table contains six records and omits those fields. Additional
tables provide repeated measurements and prior-treatment information. The
planned work is to validate the data, construct patient-level features, compare
appropriate survival or progression models, and produce predictions in the
provided submission format. The exact endpoint definition, censoring rules,
and leaderboard metric must be confirmed against the official competition
rules before modeling or reporting performance.

**Keywords:** breast cancer, clinical data, progression modeling, survival
analysis, longitudinal data, machine learning

## 1. Background and objective

Estimating progression risk from clinical records is a challenging prediction
problem: outcomes may be time-dependent, observations can be censored, and
patient data may include repeated measurements taken at different times. This
hackathon project aims to develop a reproducible modeling workflow using the
provided study data.

The competition-specific objective is not yet independently verified. In
particular, the meaning and units of `PROGRESSDAY`, whether
`PROGRESS` represents an event indicator, and the evaluation metric must be
checked in the organizer's documentation. Until then, this repository should
be treated as a project scaffold rather than a validated clinical model.

## 2. Data

The local files are organized under `data/raw/`. The supplied cohort-level
tables have the following dimensions:

| File | Records | Description |
| --- | ---: | --- |
| `train.csv` | 1,146 | Patient-level training data; includes `PROGRESS` and `PROGRESSDAY` |
| `test.csv` | 6 | Patient-level test data; outcome columns are not present |
| `sample_submission.csv` | 6 | Submission template with `USUBJID` and `prediction` |

Repeated-measurement and history tables are provided separately for the
training and test splits:

| Table | Training records | Test records | Contents indicated by fields |
| --- | ---: | ---: | --- |
| `ECG.csv` | 2,324 | 6 | ECG measurements |
| `ECOG.csv` | 4,311 | 7 | ECOG performance status |
| `PriorMED.csv` | 1,180 | 4 | Prior medications |
| `PriorRAD.csv` | 738 | 3 | Prior radiotherapy |
| `PriorSUR.csv` | 909 | 4 | Prior surgery |
| `QS1.csv` | 1,336 | 6 | Questionnaire scores |
| `QS2.csv` | 1,335 | 6 | Questionnaire scores |
| `VS.csv` | 4,632 | 8 | Vital signs and anthropometric measurements |

The supplementary tables link to cohort records using `USUBJID` and generally
contain a measurement or treatment day. They have differing numbers of rows
per patient and must be joined or summarized without using information that
would be unavailable at prediction time. The counts above describe the files
currently in this repository; they are not claims about the full competition
population.

### Data use and governance

These are clinical-study data. Use them only in accordance with the dataset
license, competition terms, and applicable privacy requirements. Do not
attempt to identify participants or use model outputs to make clinical
decisions. Verify the source, permitted uses, and any required attribution
before redistributing the data.

## 3. Planned methodology

The following is a proposed research workflow, not a description of completed
experiments:

1. **Verify the task definition.** Confirm the endpoint, time origin, units,
   event/censoring conventions, prediction horizon, and official evaluation
   metric from the competition rules.
2. **Audit the data.** Check patient-key uniqueness, split overlap, missingness,
   category consistency, outcome distributions, and alignment of repeated
   records with the patient-level tables.
3. **Prevent leakage.** Exclude outcomes and any post-outcome or
   prediction-inaccessible measurements from features. Keep all records for a
   patient within a single validation fold.
4. **Build features.** Evaluate baseline patient-level covariates and
   time-aware summaries of the longitudinal tables. Document imputation,
   encoding, and aggregation decisions.
5. **Compare models.** Select baselines only after clarifying whether the task
   is time-to-event survival prediction or a different outcome-prediction
   problem. Candidate model families suggested by the project structure
   include Cox regression, random survival forests, and boosted trees.
6. **Validate and report.** Use a reproducible, patient-level validation
   strategy aligned with the official metric. Report the metric, uncertainty,
   split design, and any subgroup or calibration checks that are required and
   supported by the data.
7. **Generate the submission.** Preserve the test `USUBJID` values and match
   the exact columns, row order requirements, and prediction format specified
   by the competition.

## 4. Results

No experiments have been run and no scores are reported. The source modules,
notebooks, and requirements files are currently empty placeholders. Results
should be added here only after the workflow is implemented and evaluated
against a documented validation protocol; leaderboard scores, if any, should
be labeled separately from local validation results.

## 5. Repository structure

```text
.
├── data/
│   └── raw/
│       ├── train.csv
│       ├── test.csv
│       ├── sample_submission.csv
│       ├── train/             # Repeated measurements and prior history
│       └── test/
├── kaggle/
│   └── submission.ipynb
├── notebooks/                 # Planned exploration and modeling notebooks
├── src/
│   ├── data/
│   ├── features/
│   ├── inference/
│   ├── models/
│   ├── preprocessing/
│   ├── survival/
│   └── train/
├── tests/
└── requirements.txt
```

The paths describe the intended organization; most listed files are empty and
do not yet implement these components.

## 6. Reproducibility and setup

There is not yet an executable training or inference workflow. The root and
Kaggle `requirements.txt` files are empty, so dependencies and supported
Python versions have not been established. Setup and run commands will be
added once the implementation and dependency set are in place.

For Kaggle execution, use the competition-provided data paths and follow its
submission instructions. Do not assume that a local output or a particular
prediction interpretation is valid until the competition schema and metric
are confirmed.

## 7. Competition reference and status

The corresponding official Kaggle competition page, exact competition slug,
rules, metric, and deadline could not be verified from the public Kaggle
search page during preparation of this README. Therefore, this document does
not claim that the event is currently open or state unverified competition
requirements.

- [Search Kaggle competitions for “Novartis”](https://www.kaggle.com/competitions?search=Novartis)

Replace this search link with the direct official competition page once its
URL is confirmed, then record the access date and relevant rule details here.

## 8. Limitations

- The dataset is small at the patient level, particularly the supplied test
  split; performance estimates may be unstable.
- The endpoint and censoring semantics have not been verified from organizer
  documentation.
- Longitudinal observations create risks of information leakage and
  inappropriate patient-level splitting.
- No preprocessing, modeling, validation, or submission code is implemented
  yet.
- This hackathon work is for research and competition purposes only and is not
  a medical device or a substitute for clinical judgment.

## 9. Citation

No dataset citation or competition citation has been confirmed. Add the
organizer's requested citation and dataset provenance here when the official
source and license are known.