# Hospital Patient Satisfaction: Confirmatory Factor Analysis (CFA) & Structural Equation Modeling (SEM)

> **Healthcare SERVQUAL Latent-Variable Modeling (`N = 300`, Stata 16 SEM → Reproducible Python Psychometric & Quality-ROI Simulator)**

[![Live Interactive App](https://img.shields.io/badge/Streamlit-Healthcare%20SEM%20Simulator-FF4B4B?logo=streamlit&logoColor=white)](https://hospital-patient-satisfaction-cfa-sem.streamlit.app)
[![Notebook](https://img.shields.io/badge/Jupyter-Walkthrough%20Notebook-F37626?logo=jupyter&logoColor=white)](notebooks/patient_satisfaction_cfa_sem.ipynb)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_sem_model.py)

> **Live Interactive Dashboard:** [`Hospital Patient Satisfaction`](https://hospital-patient-satisfaction-cfa-sem.streamlit.app)

## Executive Impact & Contribution Highlights

- **Validated** a 4-construct, 8-indicator **SERVQUAL Confirmatory Factor Analysis (CFA)** model (`N = 300`) in Stata 16 and Python, confirming strong convergent validity across every dimension (**factor loadings `0.80–0.98`**, **AVE `0.75–0.80`**, **Composite Reliability `0.86–0.89`**) and clean **Fornell-Larcker discriminant validity** (`max |r| ≤ 0.16`).
- **Quantified** direct structural impacts onto Overall Patient Satisfaction via **Structural Equation Modeling (SEM)**, identifying **Service Process ($\beta = 0.26$)** and **Medical Quality ($\beta = 0.26$)** as tied #1 investment priorities ahead of Facility Quality ($\beta = 0.20$) and Support Services ($\beta = 0.18$).
- **Built** an interactive **Streamlit Healthcare Quality ROI Simulator** (`streamlit_app.py`), a walkthrough Jupyter notebook ([patient_satisfaction_cfa_sem.ipynb](notebooks/patient_satisfaction_cfa_sem.ipynb)), and automated `pytest` verification so hospital administrators can model satisfaction uplift before allocating capital.

---

## 1. Verified CFA & SEM Results (`N = 300`)

| Latent Construct | Observed Indicators (Loadings) | AVE | Composite Reliability | Direct Path to `sat` ($\beta$) | Priority Action Lever |
|---|---|---:|---:|---:|---|
| **Service Process (SP)** | `checkup` (`0.86`), `wait_time` (`0.90`) | `0.775` | `0.873` | **0.26** | Digitize scheduling & triage to cut wait times |
| **Medical Quality (MQ)** | `doc_quality` (`0.88`), `diagnosis` (`0.85`) | `0.749` | `0.856` | **0.26** | Clinical decision support & senior physician consults |
| **Facility Quality (FQ)** | `hygiene` (`0.87`), `room_quality` (`0.89`) | `0.775` | `0.873` | **0.20** | Ward sanitation SLAs & room turnaround audits |
| **Support Services (SS)** | `friendliness` (`0.80`), `amenities` (`0.98`) | `0.800` | `0.888` | **0.18** | Front-desk empathy training & patient amenities |

---

## 2. Visual Highlights

### Structural Equation Model (SEM) Path Diagram
![SEM Path Diagram](assets/charts/01_sem_path_diagram.png)

### CFA Standardized Factor Loadings (8 SERVQUAL Indicators)
![CFA Factor Loadings](assets/charts/02_cfa_factor_loadings.png)

### Hospital Investment Priorities (Structural Path Coefficients)
![Structural Impact Priority](assets/charts/03_structural_impact_priority.png)

### Psychometric Validity (AVE, Composite Reliability & Discriminant Check)
![Psychometric Validity](assets/charts/04_psychometric_validity_ave_cr.png)

---

## 3. Repository Structure

```text
12-hospital-patient-satisfaction-cfa-sem/
├── streamlit_app.py                         # 4-tab Healthcare Quality & SEM ROI Simulator
├── notebooks/
│   └── patient_satisfaction_cfa_sem.ipynb   # Client-friendly walkthrough notebook
├── src/
│   ├── __init__.py
│   └── sem_patient_satisfaction.py          # AVE, CR, Fornell-Larcker & uplift engine
├── tests/
│   └── test_sem_model.py                    # Pytest psychometric & privacy guards
├── scripts/
│   └── generate_charts.ps1                  # Publication-grade PNG chart generator
├── assets/charts/                           # 4 verified analytical charts (1280x720 PNG)
├── docs/gemini_notebook_upload_pack.md      # NotebookLM interview prep pack
├── requirements.txt
└── .gitignore
```

---

## 4. Quick Start

```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 5. Role Attribution & Limitations
- **Role:** Individual Project (MBA Multivariate Data Analysis).
- **Limitations:** Strictly excludes licensed Stata installers/keys, classmate workbooks, and raw `.dta`/`.xlsx` files; uplift simulator assumes linear standardized structural effects from the cross-sectional `N = 300` SERVQUAL survey.
