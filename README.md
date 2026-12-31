# Hospital Patient Satisfaction: Confirmatory Factor Analysis (CFA) & Structural Equation Modeling (SEM)

[![Live Interactive App](https://img.shields.io/badge/Streamlit-Healthcare%20SEM%20Simulator-FF4B4B?logo=streamlit&logoColor=white)](https://hospital-patient-satisfaction-cfa-sem.streamlit.app)
[![Notebook](https://img.shields.io/badge/Jupyter-Walkthrough%20Notebook-F37626?logo=jupyter&logoColor=white)](notebooks/patient_satisfaction_cfa_sem.ipynb)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_sem_model.py)
[![Domain](https://img.shields.io/badge/Domain-Healthcare%20Quality%20Analytics-0D9488.svg)](#)

> **Live Interactive Dashboard:** [Hospital Patient Satisfaction CFA/SEM Simulator](https://hospital-patient-satisfaction-cfa-sem.streamlit.app)

A **Healthcare Quality & Latent-Variable Analytics** study (`N = 300` hospital patients) using **Confirmatory Factor Analysis (CFA)** and **Structural Equation Modeling (SEM)** to verify whether four SERVQUAL service dimensions truly measure distinct aspects of patient experience—and to rank where hospital leadership should invest capital for the highest patient satisfaction return.

| Project Snapshot | Details |
|---|---|
| **Business Domain** | Healthcare Operations, Patient Experience & Capital Allocation |
| **Sample & Model** | `N = 300` patients · `4` latent SERVQUAL constructs · `8` observed indicators (5-point Likert scale) |
| **Core Tools** | Stata 16 (CFA/SEM estimation), Python (`pandas`, `plotly`, `streamlit`, `pytest`), Jupyter Notebook |
| **Primary Deliverable** | Verified psychometric model, 4 analytical charts, walkthrough notebook, and an interactive Quality ROI Simulator |
| **Key Business Insight** | **Service Process ($\beta = 0.26$)** and **Medical Quality ($\beta = 0.26$)** tie as the #1 satisfaction levers—outperforming Facility ($\beta = 0.20$) and Support ($\beta = 0.18$) |

---

## 1. Business Context & Problem Statement

Hospital administrators operate with limited capital budgets and must decide whether to spend on clinical staffing, faster check-in/triage workflows, ward renovations, or front-desk hospitality. Raw patient survey averages do not tell leadership **which operational lever moves overall satisfaction the most**, nor whether survey questions are actually measuring separate service pillars.

This project applies CFA and SEM to:
1. **Validate the measurement instrument** (confirming all 8 survey questions reliably map to their 4 intended hospital service pillars without overlap).
2. **Quantify the direct impact** of each pillar on Overall Patient Satisfaction (`sat`).
3. **Simulate satisfaction uplift** so hospital managers can compare improvement scenarios before committing budget.

---

## 2. What I Did, How I Did It & Business Impact

- **Validated a 4-pillar SERVQUAL measurement model (`N = 300`):** Estimated Confirmatory Factor Analysis (CFA) in Stata 16 and replicated the psychometric verification engine in Python (`src/sem_patient_satisfaction.py`), confirming high reliability across all four constructs (**factor loadings `0.80–0.98`**, **AVE `0.75–0.80`**, **Composite Reliability `0.86–0.89`**).
- **Confirmed clean construct separation:** Executed the **Fornell-Larcker discriminant validity check**, verifying that inter-construct correlations remain near zero (`max |r| ≤ 0.16`, far below $\sqrt{\text{AVE}} \ge 0.86$) so management can treat each service pillar as an independent operational lever.
- **Ranked hospital capital investment priorities via SEM:** Quantified standardized structural path coefficients onto Overall Patient Satisfaction, establishing **Service Process ($\beta = 0.26$)** and **Medical Quality ($\beta = 0.26$)** as tied #1 priorities ahead of **Facility Quality ($\beta = 0.20$)** and **Support Services ($\beta = 0.18$)**.
- **Built an interactive Quality ROI Simulator & automated test suite:** Created a 4-tab Streamlit app (`streamlit_app.py`), a walkthrough Jupyter notebook ([notebooks/patient_satisfaction_cfa_sem.ipynb](notebooks/patient_satisfaction_cfa_sem.ipynb)), 4 publication-grade charts, and `pytest` psychometric and privacy guards ([tests/test_sem_model.py](tests/test_sem_model.py)).

---

## 3. End-to-End Analytical Workflow

```mermaid
flowchart LR
    A["1. SERVQUAL Survey<br/>N = 300 Patients<br/>8 Likert Indicators"] --> B["2. CFA Validation (Stata 16)<br/>4 Latent Constructs<br/>Loadings 0.80–0.98"]
    B --> C["3. Psychometric Audit<br/>AVE (0.75–0.80) · CR (0.86–0.89)<br/>Fornell-Larcker Check"]
    C --> D["4. Structural Model (SEM)<br/>Direct Paths (β) to<br/>Overall Satisfaction"]
    D --> E["5. Executive Simulator<br/>4-Tab Streamlit ROI App<br/>+ Pytest Verification"]
```

1. **Measurement Specification (CFA):** Mapped 8 observed patient ratings (`checkup`, `wait_time`, `doc_quality`, `diagnosis`, `hygiene`, `room_quality`, `friendliness`, `amenities`) onto 4 latent SERVQUAL constructs.
2. **Reliability & Validity Verification:** Computed Average Variance Extracted (AVE), Composite Reliability (CR), and Fornell-Larcker discriminant validity in Python from the verified Stata 16 estimates.
3. **Structural Path Estimation (SEM):** Measured the direct standardized effect ($\beta$) of each latent pillar on overall patient satisfaction (`sat`).
4. **Scenario Simulation & Delivery:** Built an interactive uplift simulator in Streamlit so hospital leaders can model projected satisfaction gains from targeted operational improvements.

---

## 4. Key Concepts Explained Simply

- **Latent Construct:** An overarching service quality theme (like *Medical Quality*) that cannot be measured by a single number, so we measure it through multiple related survey questions (*doctor quality* and *diagnosis accuracy*).
- **Confirmatory Factor Analysis (CFA):** A statistical check that proves our survey questions actually measure the specific service pillars we designed them to represent.
- **Factor Loading:** A score (`0` to `1`) showing how strongly a survey question reflects its parent pillar; values above `0.70` indicate a strong, reliable question.
- **AVE (Average Variance Extracted) & CR (Composite Reliability):** Quality checks for a survey pillar—`AVE ≥ 0.50` means the pillar explains most of its questions' variance, and `CR ≥ 0.70` means those questions consistently agree.
- **Fornell-Larcker Discriminant Validity:** A test confirming that each service pillar is genuinely distinct from the others (not measuring the same thing twice).
- **Structural Equation Modeling (SEM) Path Coefficient ($\beta$):** Shows how much Overall Patient Satisfaction increases (in standard-deviation units) when a hospital improves one service pillar by `+1 SD`, holding other pillars constant.

---

## 5. Verified CFA & SEM Results (`N = 300`)

| Latent Construct | Observed Indicators (Loadings) | AVE | Composite Reliability | Direct Path to `sat` ($\beta$) | Priority Action Lever |
|---|---|---:|---:|---:|---|
| **Service Process (SP)** | `checkup` (`0.86`), `wait_time` (`0.90`) | `0.775` | `0.873` | **0.26** | Digitize scheduling & triage to cut wait times |
| **Medical Quality (MQ)** | `doc_quality` (`0.88`), `diagnosis` (`0.85`) | `0.749` | `0.856` | **0.26** | Clinical decision support & senior physician consults |
| **Facility Quality (FQ)** | `hygiene` (`0.87`), `room_quality` (`0.89`) | `0.775` | `0.873` | **0.20** | Ward sanitation SLAs & room turnaround audits |
| **Support Services (SS)** | `friendliness` (`0.80`), `amenities` (`0.98`) | `0.800` | `0.888` | **0.18** | Front-desk empathy training & patient amenities |

---

## 6. Visual Highlights

### Structural Equation Model (SEM) Path Diagram
![SEM Path Diagram](assets/charts/01_sem_path_diagram.png)
*Complete 4-construct measurement and structural architecture linking observed SERVQUAL items to Overall Patient Satisfaction.*

### CFA Standardized Factor Loadings (8 SERVQUAL Indicators)
![CFA Factor Loadings](assets/charts/02_cfa_factor_loadings.png)
*All 8 indicators load cleanly between `0.80` and `0.98`, well above the `0.70` psychometric benchmark.*

### Hospital Investment Priorities (Structural Path Coefficients)
![Structural Impact Priority](assets/charts/03_structural_impact_priority.png)
*Service Process and Medical Quality tie at `β = 0.26`, delivering 30%–44% more satisfaction impact per unit improvement than Facility or Support upgrades.*

### Psychometric Validity (AVE, Composite Reliability & Discriminant Check)
![Psychometric Validity](assets/charts/04_psychometric_validity_ave_cr.png)
*Every construct exceeds `AVE ≥ 0.50` and `CR ≥ 0.70`, with Fornell-Larcker confirming clean separation across all four pillars.*

---

## 7. Repository Structure & Quick Start

```text
Hospital-Patient-Satisfaction-CFA-SEM/
├── assets/charts/                           # 4 verified analytical charts (1280×720 PNG)
│   ├── 01_sem_path_diagram.png
│   ├── 02_cfa_factor_loadings.png
│   ├── 03_structural_impact_priority.png
│   └── 04_psychometric_validity_ave_cr.png
├── docs/
│   └── gemini_notebook_upload_pack.md
├── notebooks/
│   └── patient_satisfaction_cfa_sem.ipynb   # Step-by-step walkthrough notebook
├── scripts/
│   └── generate_charts.ps1                  # Chart generation script
├── src/
│   ├── __init__.py
│   └── sem_patient_satisfaction.py          # AVE, CR, Fornell-Larcker & uplift engine
├── tests/
│   └── test_sem_model.py                    # Pytest psychometric & privacy guards
├── streamlit_app.py                         # 4-tab Healthcare Quality & SEM ROI Simulator
├── requirements.txt
├── .gitattributes
├── .gitignore
└── README.md
```

### Quick Start
```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 8. Data Governance, Limitations & Role

- **Role:** Individual Project (MBA Multivariate Data Analysis).
- **Data Governance & Limitations:** Excludes licensed Stata binaries/keys and raw `.dta`/`.xlsx` survey files; all reported loadings and paths are verified summary outputs from the `N = 300` Stata 16 SEM run. The uplift simulator assumes linear standardized structural effects from cross-sectional survey data.
