<div align="center">

<!-- 🌸 Soft Pastel Wave Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:FADADD,50:E6E0F8,100:D4ECFC&height=210&section=header&text=Cognitive%20Neuroscience&fontSize=42&fontColor=4A4458&fontAlignY=38&desc=MMN%20%26%20Predictive%20Coding%20Pipeline%20%E2%9C%A8&descAlignY=58&descSize=17&animation=fadeIn" width="100%" alt="Cognitive Neuroscience pastel header banner" />

<!-- 🎀 Pastel Status & Stack Badges -->
<p>
  <img src="https://img.shields.io/badge/R-Pipeline-E6E0F8?style=for-the-badge&logo=r&logoColor=5E548E&labelColor=F5F2FC" alt="R Pipeline" />
  <img src="https://img.shields.io/badge/Python-Companion-D4ECFC?style=for-the-badge&logo=python&logoColor=3D6B8C&labelColor=EEF7FE" alt="Python Companion" />
  <img src="https://img.shields.io/badge/Model-LMM%20(lme4)-FADADD?style=for-the-badge&labelColor=FFF0F2" alt="LMM lme4" />
  <img src="https://img.shields.io/badge/Paradigm-Auditory%20MMN-D8F3E5?style=for-the-badge&labelColor=EFFAF4" alt="Auditory MMN" />
  <img src="https://img.shields.io/badge/Status-Reproducible-FFF2CC?style=for-the-badge&labelColor=FFF9E6" alt="Reproducible" />
</p>

<!-- 🫧 Quick Navigation -->
<p>
  <a href="#-overview">Overview</a> &nbsp;·&nbsp;
  <a href="#-pipeline-flow">Pipeline</a> &nbsp;·&nbsp;
  <a href="#-visual-gallery">Gallery</a> &nbsp;·&nbsp;
  <a href="#-quick-start">Quick Start</a> &nbsp;·&nbsp;
  <a href="#-repository-map">Structure</a> &nbsp;·&nbsp;
  <a href="#-companion-materials">Deck &amp; Web</a>
</p>

<br/>

<img src="./lmm_neuroscience_analysis.png" width="88%" alt="Summary visual of linear mixed-effects MMN predictive coding analysis" />
<br/>
<sub><em>End-to-end linear mixed-effects summary for simulated auditory Mismatch Negativity (MMN) responses</em></sub>

</div>

<p align="center">✧ ─── ⋆⋅🌸⋅⋆ ─── ✧</p>

## 🧠 Overview

When the brain expects one sound and hears another, it registers the mismatch automatically—often before conscious attention catches up. This repository bridges computational neuroscience with reproducible statistical engineering by modeling **Mismatch Negativity (MMN)** under a predictive coding framework, turning a simulated auditory oddball paradigm into a structured, single-command workflow (3 staged R scripts; 5 output figures; 2 CSV result tables; 1 slide deck and web view).

- **Signal Generation & Processing:** `01_generate_data.R` synthesizes the auditory oddball ERP dataset, and `02_analyze_mmn.R` applies baseline correction before generating both waveform plots (`01_erp_waveforms.png`) and the standard-versus-deviant difference wave (`02_difference_wave.png`).
- **Hierarchical Modeling:** To test whether grand averages mask subject-level variation, `03_lmm_mmn.R` fits Linear Mixed-Effects Models (`lme4`) linking surprisal to ERP amplitude. Higher surprisal elicits larger negative deflections (`03_surprisal_regression.png`), aligning with predictive coding theory. At the same time, subject slope plots (`04_lmm_subject_slopes.png`) and model diagnostics (`05_lmm_diagnostics.png`) surface individual differences in error encoding that simple averages flatten out.
- **Reproducibility & Communication:** Fixed-effect and subject-level estimates are exported directly (`lmm_fixed_effects.csv`; `lmm_subject_estimates.csv`) alongside an environment snapshot (`session_info.txt`). Paired with a companion Python script (`cogneuro.py`), web documentation (`index.html`), and a presentation deck (`Cognitive_Neuroscience_MMN_Predictive_Deck.pdf`), the workflow remains straightforward to inspect, rerun, and share.

<p align="center">✧ ─── ⋆⋅🫧⋅⋆ ─── ✧</p>

## 🌸 Pipeline Flow

The master runner (`run_all.R`) executes every R stage sequentially, passing simulated ERP trials cleanly into modeling and reporting artifacts.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"lineColor": "#9E8FB2", "fontFamily": "Inter, Plus Jakarta Sans, sans-serif"}}}%%
flowchart LR
    R["🎀 run_all.R<br/>Master Runner"] --> S1["🎧 01_generate_data.R<br/>Simulated Oddball ERP"]
    S1 --> S2["🌊 02_analyze_mmn.R<br/>Baseline & Difference Wave"]
    S2 --> S3["📐 03_lmm_mmn.R<br/>LMM Surprisal Modeling"]
    S2 --> P1["🌸 Waveform & MMN Plots<br/>01–02 PNGs"]
    S3 --> P2["💜 Surprisal, Slopes & Diagnostics<br/>03–05 PNGs"]
    S3 --> C1["🫧 Result Tables & Env<br/>2 CSVs + session_info.txt"]

    style R fill:#FFF2CC,stroke:#E6C875,stroke-width:2px,color:#4A4458
    style S1 fill:#FADADD,stroke:#E8A8B3,stroke-width:2px,color:#4A4458
    style S2 fill:#E6E0F8,stroke:#BFAFE6,stroke-width:2px,color:#4A4458
    style S3 fill:#D4ECFC,stroke:#98C8EB,stroke-width:2px,color:#4A4458
    style P1 fill:#FADADD,stroke:#E8A8B3,stroke-width:1.5px,color:#4A4458
    style P2 fill:#E6E0F8,stroke:#BFAFE6,stroke-width:1.5px,color:#4A4458
    style C1 fill:#D8F3E5,stroke:#9AD1B5,stroke-width:1.5px,color:#4A4458
```

<p align="center">✧ ─── ⋆⋅✨⋅⋆ ─── ✧</p>

## 📊 Visual Gallery

Click any pastel drawer below to inspect the generated ERP waveforms, regression views, and model diagnostics without leaving the page.

<details open>
<summary><strong>🌷 Signal &amp; Difference Wave Outputs (<code>01–02</code>)</strong></summary>
<br/>

| Grand-Average ERP Waveforms | Standard vs. Deviant Difference Wave |
| :---: | :---: |
| <img src="./outputs/01_erp_waveforms.png" width="100%" alt="ERP waveforms plot" /> | <img src="./outputs/02_difference_wave.png" width="100%" alt="MMN difference wave plot" /> |
| <sub><code>outputs/01_erp_waveforms.png</code></sub> | <sub><code>outputs/02_difference_wave.png</code></sub> |

</details>

<details>
<summary><strong>💜 Surprisal, Subject Slopes &amp; Diagnostics (<code>03–05</code>)</strong></summary>
<br/>

| Surprisal Regression | Subject-Level LMM Slopes | Model Diagnostics |
| :---: | :---: | :---: |
| <img src="./outputs/03_surprisal_regression.png" width="100%" alt="Surprisal regression plot" /> | <img src="./outputs/04_lmm_subject_slopes.png" width="100%" alt="LMM subject slopes plot" /> | <img src="./outputs/05_lmm_diagnostics.png" width="100%" alt="LMM diagnostics plot" /> |
| <sub><code>outputs/03_surprisal_regression.png</code></sub> | <sub><code>outputs/04_lmm_subject_slopes.png</code></sub> | <sub><code>outputs/05_lmm_diagnostics.png</code></sub> |

</details>

<p align="center">✧ ─── ⋆⋅🎀⋅⋆ ─── ✧</p>

## 🚀 Quick Start

Clone the repository and run the full R pipeline from one command:

```bash
git clone [https://github.com/lutviabdullah/cognitive-neuroscience.git](https://github.com/lutviabdullah/cognitive-neuroscience.git)
cd cognitive-neuroscience
```

```r
# Run all three stages (data generation, ERP analysis, and LMM modeling)
source("run_all.R")
```

To run from Terminal instead of RStudio, or to explore the companion Python script:

```bash
Rscript run_all.R
python3 cogneuro.py
```

Check `outputs/session_info.txt` for the exact R version and loaded package snapshot used during execution.

<p align="center">✧ ─── ⋆⋅🌷⋅⋆ ─── ✧</p>

## 📁 Repository Map

<details>
<summary><strong>🪄 Expand full directory tree (24 entries)</strong></summary>

```text
cognitive-neuroscience/
├── .gitattributes
├── .gitignore
├── README.md
├── run_all.R                                   # Single-command master runner
├── 01_generate_data.R                          # Simulated oddball ERP generation
├── 02_analyze_mmn.R                            # Baseline correction & ERP plots
├── 03_lmm_mmn.R                                # Linear Mixed-Effects Modeling (lme4)
├── cogneuro.py                                 # Companion Python analysis script
├── cogsci.ipynb                                # Placeholder notebook (currently empty)
├── index.html                                  # Standalone web documentation view
├── Cognitive_Neuroscience_MMN_Predictive_Deck.pdf  # Presentation slide deck
├── lmm_neuroscience_analysis.png               # Hero summary visualization
├── data/
│   └── .gitkeep                                # Placeholder for generated data files
└── outputs/
    ├── 01_erp_waveforms.png                    # ERP waveform comparison
    ├── 02_difference_wave.png                  # MMN difference wave
    ├── 03_surprisal_regression.png             # Surprisal vs. amplitude fit
    ├── 04_lmm_subject_slopes.png               # Individual subject slopes
    ├── 05_lmm_diagnostics.png                  # Residual & model diagnostics
    ├── lmm_fixed_effects.csv                   # Exported fixed-effect estimates
    ├── lmm_subject_estimates.csv               # Exported subject-level estimates
    └── session_info.txt                        # Reproducibility environment snapshot
```

</details>

<p align="center">✧ ─── ⋆⋅💜⋅⋆ ─── ✧</p>

## 📚 Companion Materials

| Resource | File | Purpose |
| :--- | :--- | :--- |
| **Slide Deck** | [`Cognitive_Neuroscience_MMN_Predictive_Deck.pdf`](./Cognitive_Neuroscience_MMN_Predictive_Deck.pdf) | Concise presentation walkthrough of MMN theory, pipeline design, and findings |
| **Web View** | [`index.html`](./index.html) | Browser-ready documentation page for reviewing the project visually |
| **Python Script** | [`cogneuro.py`](./cogneuro.py) | Companion Python implementation alongside the primary R workflow |
| **CSV Estimates** | [`lmm_fixed_effects.csv`](./outputs/lmm_fixed_effects.csv) · [`lmm_subject_estimates.csv`](./outputs/lmm_subject_estimates.csv) | Ready-to-inspect model coefficient exports |

<br/>

<div align="center">
  <sub><strong>Built with care by Lutvi Abdullah</strong> · Where computational neuroscience meets reproducible data storytelling 🌱</sub>
</div>

<!-- 🌸 Soft Pastel Wave Footer -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:D8F3E5,50:E6E0F8,100:FADADD&height=110&section=footer" width="100%" alt="Pastel wave footer" />
