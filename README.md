# Predictive Cognitive & Neuroscience for Mismatch Negativity (MMN) 🧠🎧

A simple **Cognitive Neuroscience** project in R to explore how the brain reacts to surprises using the **Auditory Oddball Paradigm**, **Mismatch Negativity (MMN)**, and **Linear Mixed-Effects Models (LMM)**.

For a guided, interactive introduction to cognitive science, neuroscience, and the MMN demo, open [`index.html`](index.html) in a browser. It works as a standalone page and needs no extra packages.

[The Idea](#-the-idea) • [Files](#-project-files) • [Visuals](#-visual-gallery) • [Run It](#-quick-start) • [Mini Quiz](#-quick-brain-quiz)

---

## 💡 The Idea

Your brain doesn't just wait around for sounds—it constantly tries to **predict** what comes next. In **Predictive Coding**:
1. Your brain makes a **prediction** about the next sound (*beep... beep... beep...*).
2. When it matches, brain activity stays pretty chill.
3. When a surprise sound happens (*...BOOP!*), a **prediction error** pops up! On EEG, we spot this as a negative dip called **Mismatch Negativity (MMN)** around `130–220 ms` after the sound.

We measure how "surprising" a sound is using **Shannon Surprisal**:

$$
I(x) = -\log_2 P(x)
$$

| Condition | Probability $P(x)$ | Surprisal (bits) | What the Brain Thinks |
| :--- | :---: | :---: | :--- |
| 🟢 `Standard` | `0.80` (80%) | `0.322` | *"Yep, expected that."* |
| 🟡 `Deviant_Small` | `0.15` (15%) | `2.737` | *"Wait, was that a little different?"* |
| 🔴 `Deviant_Large` | `0.05` (5%) | `4.322` | *"Whoa, didn't see that coming!"* |

---

## 🗺️ Project Files

```text
Cognitive-Neuroscience/
├── 01_generate_data.R                          # Simulates 25 subjects × 200 trials (305,000 rows)
├── 02_analyze_mmn.R                   # Baseline correction, Grand-Average ERP, paired t-tests
├── 03_lmm_mmn.R                    # Linear Mixed-Effects Models (lme4 & lmerTest)
├── data/
│   └── oddball_predictive_coding.csv
└── outputs/
    ├── 01_erp_waveforms.png        # Grand-Average ERP (negative plotted up)
    ├── 02_difference_wave.png      # Pure MMN (Deviant - Standard)
    ├── 03_surprisal_regression.png # Surprisal vs. MMN amplitude
    ├── 04_lmm_subject_slopes.png   # Subject variation vs. population trend
    ├── 05_lmm_diagnostics.png      # Residuals vs. Fitted & Q-Q Plot
    ├── lmm_fixed_effects.csv       # Fixed-effect stats table
    └── lmm_subject_estimates.csv   # Subject-level LMM coefficients
```

---

## 📊 Visual Gallery

Click any dropdown below to open the generated plots!

<details>
<summary><b>📈 1. Grand-Average ERP Waveforms</b></summary>
<br>
Shows the average brain response for Standard, Deviant Small, and Deviant Large trials (negative plotted up, classic EEG style).
<br><br>
<img src="outputs/01_erp_waveforms.png" alt="Grand-Average ERP Waveforms" width="100%">
</details>

<details>
<summary><b>⚡ 2. Difference Waveform (Pure MMN)</b></summary>
<br>
Subtracting <code>Standard</code> from <code>Deviant</code> isolates the pure prediction error signal around <code>130–220 ms</code>.
<br><br>
<img src="outputs/02_difference_wave.png" alt="Difference Waveform" width="100%">
</details>

<details>
<summary><b>📉 3. Surprisal vs. MMN Amplitude</b></summary>
<br>
Higher surprisal (rarer sound) leads to a bigger negative MMN deflection.
<br><br>
<img src="outputs/03_surprisal_regression.png" alt="Surprisal Regression" width="100%">
</details>

<details>
<summary><b>👥 4. LMM: Individual Subject Slopes</b></summary>
<br>
Every participant has their own baseline and sensitivity, modeled with <code>lme4</code>.
<br><br>
<img src="outputs/04_lmm_subject_slopes.png" alt="LMM Subject Slopes" width="100%">
</details>

<details>
<summary><b>🔍 5. LMM Diagnostics</b></summary>
<br>
Quick check of the model residuals (Residuals vs. Fitted & Normal Q-Q Plot).
<br><br>
<img src="outputs/05_lmm_diagnostics.png" alt="LMM Diagnostics" width="100%">
</details>

---

## 🚀 Quick Start

Want to try it on your own laptop? Just check off the steps as you go:

- [ ] **1. Clone this repo**
  ```bash
  git clone https://github.com/lutviabdullah/Cognitive-Neuroscience.git
  cd Cognitive-Neuroscience
  ```
- [ ] **2. Install the R packages**
  ```bash
  Rscript -e 'install.packages(c("dplyr", "tidyr", "ggplot2", "lme4", "lmerTest"), repos = "https://cloud.r-project.org")'
  ```
- [ ] **3. Run the 3 scripts in order**
  ```bash
  Rscript 01_generate_data.R          # generates oddball_predictive_coding.csv
  Rscript 02_analyze_mmn.R   # ERP averaging, t-tests & plots 1-3
  Rscript 03_lmm_mmn.R    # LMM, diagnostics & plots 4-5
  ```

<details>
<summary><b>💡 Want to swap in real EEG data (like ERP CORE)?</b></summary>
<br>
Open <code>03_lmm_mmn.R</code> and update the 6 config lines right at the top (<code>DATA_PATH</code>, <code>BASE_START</code>, <code>BASE_END</code>, <code>MMN_START</code>, <code>MMN_END</code>, and <code>DO_BASELINE</code>), then run <code>Rscript 03_lmm_mmn.R</code> again!
</details>

---

## 🧪 Quick Brain Quiz

Click each question to see the answer:

<details>
<summary><b>Q1: Why do we plot negative values UP in ERP graphs?</b></summary>
<br>
It's a classic EEG tradition! Early neuroscientists wired their amplifiers so negative voltage pointed upward, and the habit stuck around in cognitive neuroscience papers today.
</details>

<details>
<summary><b>Q2: Why use LMM instead of a regular <code>lm()</code>?</b></summary>
<br>
Because each participant does 200 trials! Those trials aren't independent, so LMM accounts for individual differences (random intercepts & slopes) while keeping the stats clean even if trial counts are unbalanced.
</details>

<details>
<summary><b>Q3: What happens when a sound is rarer (higher surprisal)?</b></summary>
<br>
The brain gets more surprised, so the prediction error—and the negative MMN peak—gets bigger.
</details>

---

Made with R by [**lutviabdullah**](https://github.com/lutviabdullah) — feel free to give it a ⭐ if you found it useful!
