# Hackathon Rebuild

> A research-oriented collection of reproducible hackathon machine-learning
> projects, organized by year, domain, and competition.

## Abstract

**Hackathon Rebuild** is a repository for reconstructing, documenting, and
reproducing data science and machine-learning hackathon solutions. It separates
experiments into self-contained project directories and emphasizes transparent
data preparation, modeling, validation, and submission workflows.

The repository currently contains one project:

- **2027 / Machine Learning / Novartis Breast Cancer Progression Modeling**

That project provides clinical tabular and longitudinal data, a proposed
machine-learning structure, notebooks, tests, and a Kaggle submission scaffold.
The implementation is at an early stage: source modules and notebooks are
currently empty placeholders, and no experimental results have been produced.

**Keywords:** hackathons, machine learning, survival analysis, breast cancer,
clinical research, reproducible research, Kaggle

## 1. Repository purpose

The repository is intended to support a consistent research and engineering
workflow across hackathons. Each project should document:

1. the task and data source;
2. the preprocessing and feature-engineering methods;
3. the validation strategy and leakage controls;
4. the models and experimental results;
5. the final submission pipeline;
6. limitations, governance, and reproducibility requirements.

The long-term structure is designed to separate exploratory work from reusable
code. Notebooks may be used for analysis and communication, while source
modules should contain the data, preprocessing, feature, training, evaluation,
and inference logic needed for a reproducible run.

## 2. Repository structure

```text
.
├── 2027/
│   └── machine-learning/
│       └── novartis-breast-cancer/
│           ├── data/
│           ├── kaggle/
│           ├── notebooks/
│           ├── src/
│           ├── tests/
│           ├── requirements.txt
│           └── readme.md
├── LICENSE
└── readme.md
```

### 2.1 Directory conventions

- `YEAR/` identifies the hackathon year.
- `DOMAIN/` identifies the problem area, such as `machine-learning`.
- `PROJECT/` contains all files associated with one task.
- `data/` contains raw or processed datasets. Raw data should remain unchanged.
- `notebooks/` contains exploratory and experimental analyses.
- `src/` contains reusable implementation code.
- `tests/` contains automated checks for data, preprocessing, features,
  predictions, and related behavior.
- `kaggle/` contains competition-specific submission assets.

## 3. Current projects

| Project | Domain | Status | Summary |
| --- | --- | --- | --- |
| [Novartis Breast Cancer Progression Modeling](2027/machine-learning/novartis-breast-cancer/readme.md) | Machine learning / clinical survival analysis | Scaffold | Predicts breast cancer progression using patient-level and longitudinal clinical records |

Project directories may contain incomplete placeholders. A project README
should be consulted for its current implementation status and validated
results; root-level repository status should not be interpreted as proof that
individual projects are complete.

## 4. Novartis breast cancer project

The first project is organized around a clinical tabular dataset for breast
cancer progression modeling. The repository includes:

- 1,146 patient-level training records;
- six patient-level test records;
- sample submission data;
- longitudinal ECG, ECOG, questionnaire, vital-sign, medication, radiotherapy,
  and surgery tables;
- planned modules for loading, validation, preprocessing, feature engineering,
  survival modeling, training, evaluation, and submission;
- a scaffold of notebooks and tests.

The competition endpoint, censoring convention, prediction horizon, and
evaluation metric have not yet been independently verified. Accordingly, no
clinical claims or model performance results are reported.

See the [project README](2027/machine-learning/novartis-breast-cancer/readme.md)
for the data inventory and proposed methodology.

## 5. General methodology

Projects added to this repository should use a reproducible research workflow:

1. **Problem definition:** specify the endpoint, prediction target, time origin,
   and official evaluation metric.
2. **Data provenance:** document data sources, licenses, known limitations,
   privacy constraints, and allowed uses.
3. **Data validation:** verify identifiers, schemas, missing values, category
   consistency, split overlap, and temporal ordering.
4. **Leakage prevention:** separate validation records before preprocessing,
   avoid future or outcome-derived features, and keep patient records within
   one split or validation fold.
5. **Preprocessing:** implement deterministic cleaning, encoding, missing-value
   treatment, and longitudinal aggregation.
6. **Model development:** establish baselines, compare relevant model families,
   tune parameters using a documented validation scheme, and retain model
   and data versions.
7. **Evaluation:** report the official metric and relevant secondary measures
   with confidence or uncertainty estimates where appropriate.
8. **Submission:** generate the exact required schema and validate it before
   submission to the competition platform.

## 6. Results and reporting

Experimental results should be recorded only after the underlying code has
been run and the validation setup has been documented. Tables and figures
should distinguish:

- local validation results;
- cross-validation or held-out test results;
- official leaderboard results;
- post-processing and calibration experiments.

No results are currently reported because the existing project files are
placeholders and no end-to-end training workflow has been implemented.

## 7. Setup

The repository has no root-level dependency manifest or common setup script.
Because project dependencies differ, environment setup should be performed
inside the relevant project directory.

For the current breast cancer project:

```bash
cd 2027/machine-learning/novartis-breast-cancer
```

However, the project `requirements.txt` files are currently empty and no
verified install or run commands are available. Setup instructions should be
added after dependencies are declared and the implementation is executable.

## 8. Development conventions

Contributors should follow these conventions:

- preserve raw data and document every derived artifact;
- use patient or record-level splits that prevent leakage;
- keep data preparation and feature logic separate from model logic;
- use deterministic random seeds when results must be reproducible;
- add focused tests for data validation and prediction behavior;
- report assumptions and limitations explicitly;
- do not present unverified hackathon results as clinical findings.

The repository does not currently define a shared test runner or package
manager. Project-specific commands should be documented in project READMEs
once implementations exist.

## 9. Data governance and safety

Hackathon datasets may contain sensitive or de-identified clinical information.
Data use must comply with:

- the source dataset license;
- competition terms and submission rules;
- privacy and data-sharing requirements;
- applicable institutional and regulatory policies.

Do not attempt to re-identify participants. Do not redistribute restricted
data. Do not use research outputs for diagnosis, treatment, or other clinical
decisions without appropriate validation and professional oversight.

## 10. Limitations

- The repository is new and primarily contains project scaffolding.
- The current project lacks implemented source code and completed experiments.
- Dependency manifests and reproducible setup commands are incomplete.
- No benchmark, cross-validation result, leaderboard result, or statistical
  uncertainty estimate is currently available.
- Future projects must retain their own provenance and licensing information.

## 11. Contributing

Contributions are welcome after a project and its scope are clearly identified.
Good contributions include:

- completed data-validation and preprocessing modules;
- leakage-safe baselines and model implementations;
- reproducible notebooks;
- project-specific tests;
- documented experiments and result tables;
- corrected source citations and licensing information.

Before submitting changes, verify that unrelated files are not modified and
that the README accurately distinguishes implemented behavior from planned
work.

## 12. License

The repository-level source and documentation are licensed under the
[MIT License](LICENSE).

This license does not automatically apply to competition datasets or third-party
assets placed in project directories. Each project must separately verify and
document the terms for its data and external dependencies.

## 13. Citation

If this repository is used in a report or presentation, cite it with:

```text
codewithraphael. (2026). Hackathon Rebuild: Reproducible Hackathon Machine
Learning Projects. GitHub repository.
```

Update this entry with a release, version, DOI, or project-specific citation
when available. The original competition and dataset organizers must be cited
according to their own attribution requirements.