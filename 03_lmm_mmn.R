# 03_lmm_mmn.R
library(dplyr)
library(tidyr)
library(ggplot2)
library(lme4)
library(lmerTest)

# =====================================================================
# 1. KONFIGURASI DATASET (ubah bagian ini saat pindah ke data ERP CORE)
# =====================================================================
DATA_PATH   <- "data/oddball_predictive_coding.csv"
BASE_START  <- -100   # ERP CORE umumnya: -200
BASE_END    <- 0
MMN_START   <- 130    # ERP CORE (Kappenman et al., 2021): umumnya 125
MMN_END     <- 220    # ERP CORE (Kappenman et al., 2021): umumnya 225
DO_BASELINE <- TRUE   # Ubah ke FALSE jika CSV sudah baseline-corrected

dir.create("outputs", showWarnings = FALSE)

# =====================================================================
# 2. IMPOR & PERSIAPAN DATA
# =====================================================================
eeg_raw <- read.csv(DATA_PATH, stringsAsFactors = FALSE)

# Pastikan kolom wajib tersedia
req_cols <- c("subject_id", "trial_id", "condition", "time_ms", "eeg_uv")
missing_cols <- setdiff(req_cols, names(eeg_raw))
if (length(missing_cols) > 0) {
  stop("Kolom berikut belum ada di CSV: ", paste(missing_cols, collapse = ", "))
}

# Atur urutan faktor condition (Standard sebagai referensi utama)
cond_levels <- unique(as.character(eeg_raw$condition))
if (all(c("Standard", "Deviant_Small", "Deviant_Large") %in% cond_levels)) {
  cond_levels <- c("Standard", "Deviant_Small", "Deviant_Large")
} else if ("Standard" %in% cond_levels) {
  cond_levels <- c("Standard", setdiff(cond_levels, "Standard"))
}
eeg_raw$condition  <- factor(eeg_raw$condition, levels = cond_levels)
eeg_raw$subject_id <- factor(eeg_raw$subject_id)

# Hitung surprisal otomatis jika belum tersedia tetapi kolom prob ada
if (!"surprisal" %in% names(eeg_raw) && "prob" %in% names(eeg_raw)) {
  eeg_raw$surprisal <- -log2(eeg_raw$prob)
}

# Baseline correction per subjek x kondisi x trial
if (DO_BASELINE) {
  eeg_bc <- eeg_raw |>
    group_by(subject_id, condition, trial_id) |>
    mutate(
      baseline_uv = mean(eeg_uv[time_ms >= BASE_START & time_ms <= BASE_END], na.rm = TRUE),
      eeg_bc_uv   = eeg_uv - baseline_uv
    ) |>
    ungroup()
} else {
  eeg_bc <- eeg_raw |> mutate(eeg_bc_uv = eeg_uv)
}

# Agregasi amplitudo jendela MMN per single-trial
group_cols <- intersect(c("subject_id", "condition", "trial_id", "surprisal"), names(eeg_bc))
trial_window <- eeg_bc |>
  filter(time_ms >= MMN_START, time_ms <= MMN_END) |>
  group_by(across(all_of(group_cols))) |>
  summarise(mean_uv = mean(eeg_bc_uv, na.rm = TRUE), .groups = "drop")

n_cond <- nlevels(trial_window$condition)
n_subj <- nlevels(trial_window$subject_id)
cat(sprintf(
  "Data LMM siap: %d baris | %d partisipan | %d kondisi | jendela %d-%d ms\n",
  nrow(trial_window), n_subj, n_cond, MMN_START, MMN_END
))

# =====================================================================
# 3. MODEL KONDISI KATEGORIKAL (cocok untuk simulasi & ERP CORE 2 kondisi)
# =====================================================================
cat("\n=== [A] LMM Kontras Kondisi (Referensi: ", levels(trial_window$condition)[1], ") ===\n", sep = "")
m_cond <- lmer(mean_uv ~ condition + (1 | subject_id), data = trial_window, REML = TRUE)
print(summary(m_cond))

# Cek jika ada lebih dari 1 trial per sel, uji apakah random slope kondisi perlu
trials_per_cell <- trial_window |>
  count(subject_id, condition) |>
  summarise(max_n = max(n)) |>
  pull(max_n)

if (n_cond == 2 && trials_per_cell >= 5) {
  m_cond_rs <- lmer(mean_uv ~ condition + (1 + condition | subject_id),
                    data = trial_window, REML = TRUE)
  if (!isSingular(m_cond_rs)) {
    cat("\nPerbandingan Random Intercept vs Random Slope (Kondisi):\n")
    print(anova(m_cond, m_cond_rs, refit = FALSE))
  } else {
    cat("Catatan: m_cond_rs singular — tetap gunakan random intercept (m_cond).\n")
  }
}

# =====================================================================
# 4. MODEL PREDICTIVE CODING BERBASIS SURPRISAL (utama untuk >= 3 level)
# =====================================================================
has_surprisal <- "surprisal" %in% names(trial_window) &&
  length(unique(trial_window$surprisal)) >= 3

if (has_surprisal) {
  cat("\n=== [B] LMM Predictive Coding: Surprisal (Single-Trial) ===\n")

  # Fixed-effect comparison: wajib pakai REML = FALSE (Maximum Likelihood)
  m0_ml <- lmer(mean_uv ~ 1 + (1 | subject_id), data = trial_window, REML = FALSE)
  m1_ml <- lmer(mean_uv ~ surprisal + (1 | subject_id), data = trial_window, REML = FALSE)

  cat("\n--- Likelihood Ratio Test: Apakah surprisal memperbaiki model? ---\n")
  print(anova(m0_ml, m1_ml))

  # Random-effect comparison: pakai REML = TRUE dan refit = FALSE
  m1_reml <- lmer(mean_uv ~ surprisal + (1 | subject_id), data = trial_window, REML = TRUE)
  m2_reml <- lmer(mean_uv ~ surprisal + (1 + surprisal | subject_id),
                  data = trial_window, REML = TRUE)

  if (isSingular(m2_reml)) {
    cat("\nPeringatan: model random-slope (m2) singular. Mencoba korelasi nol (||)...\n")
    m2_unc <- lmer(mean_uv ~ surprisal + (1 + surprisal || subject_id),
                   data = trial_window, REML = TRUE)
    if (!isSingular(m2_unc)) {
      m_best <- m2_unc
      print(anova(m1_reml, m2_unc, refit = FALSE))
    } else {
      cat("Tetap singular — memilih random-intercept model (m1_reml).\n")
      m_best <- m1_reml
    }
  } else {
    cat("\n--- LRT Random Effects: Random Intercept vs Random Slope ---\n")
    lrt_re <- anova(m1_reml, m2_reml, refit = FALSE)
    print(lrt_re)
    m_best <- if (lrt_re$`Pr(>Chisq)`[2] < 0.05) m2_reml else m1_reml
  }

  cat("\n--- Ringkasan Model Terbaik ---\n")
  print(summary(m_best))

  # Confidence Interval (Wald — cepat untuk single-trial)
  cat("\n--- 95% Confidence Interval (Wald) ---\n")
  print(confint(m_best, method = "Wald"))

  # ICC & aproksimasi Nakagawa R2 dari model random-intercept (m1_reml)
  vc <- as.data.frame(VarCorr(m1_reml))
  idx_int  <- which(vc$grp == "subject_id" & !is.na(vc$var1) & vc$var1 == "(Intercept)")
  idx_res  <- which(vc$grp == "Residual")
  var_subj <- vc$vcov[idx_int]
  var_res  <- vc$vcov[idx_res]
  var_fix  <- var(predict(m1_reml, re.form = NA))

  icc    <- var_subj / (var_subj + var_res)
  r2_m   <- var_fix / (var_fix + var_subj + var_res)
  r2_c   <- (var_fix + var_subj) / (var_fix + var_subj + var_res)
  cat(sprintf("\nICC (variasi antar subjek, m1): %.3f\n", icc))
  cat(sprintf("Aproksimasi R2 Marginal (surprisal saja): %.4f | R2 Conditional (+ subjek): %.4f\n",
              r2_m, r2_c))

  # Ekspor tabel fixed effects & koefisien per subjek
  fe_tbl <- as.data.frame(summary(m_best)$coefficients)
  fe_tbl$term <- rownames(fe_tbl)
  rownames(fe_tbl) <- NULL
  fe_tbl <- fe_tbl[, c("term", setdiff(names(fe_tbl), "term"))]
  write.csv(fe_tbl, "outputs/lmm_fixed_effects.csv", row.names = FALSE)

  subj_tbl <- coef(m_best)$subject_id
  subj_tbl$subject_id <- rownames(subj_tbl)
  rownames(subj_tbl) <- NULL
  write.csv(subj_tbl, "outputs/lmm_subject_estimates.csv", row.names = FALSE)

  # Visualisasi: garis prediksi tiap subjek vs efek tetap populasi
  s_vals <- sort(unique(trial_window$surprisal))
  pred_grid <- expand.grid(subject_id = levels(trial_window$subject_id), surprisal = s_vals)
  pred_grid$pred_subj <- predict(m_best, newdata = pred_grid)

  pred_pop <- data.frame(surprisal = s_vals)
  pred_pop$pred_fixed <- predict(m_best, newdata = pred_pop, re.form = NA)

  p_slopes <- ggplot() +
    geom_line(
      data = pred_grid,
      aes(x = surprisal, y = pred_subj, group = subject_id),
      color = "#64748B", alpha = 0.45, linewidth = 0.6
    ) +
    geom_line(
      data = pred_pop,
      aes(x = surprisal, y = pred_fixed),
      color = "#B23A48", linewidth = 1.4
    ) +
    geom_point(
      data = pred_pop,
      aes(x = surprisal, y = pred_fixed),
      color = "#B23A48", size = 3
    ) +
    scale_y_reverse() +
    labs(
      title    = "LMM Predictive Coding: Efek Tetap vs. Variasi Individu",
      subtitle = sprintf("Garis abu-abu: prediksi tiap subjek (N=%d) | Merah: efek populasi", n_subj),
      x = "Surprisal (-log2 P, bit)",
      y = sprintf("Prediksi Amplitudo %d-%d ms (µV, negatif ke atas)", MMN_START, MMN_END)
    ) +
    theme_minimal(base_size = 12)

  ggsave("outputs/04_lmm_subject_slopes.png", p_slopes, width = 8.5, height = 5.2, dpi = 300)
} else {
  cat("\nCatatan: Data memiliki < 3 level surprisal (mis. ERP CORE Standard vs Deviant).\n")
  cat("Analisis utama menggunakan model kontras kondisi (m_cond).\n")
  m_best <- m_cond

  fe_tbl <- as.data.frame(summary(m_best)$coefficients)
  fe_tbl$term <- rownames(fe_tbl)
  rownames(fe_tbl) <- NULL
  fe_tbl <- fe_tbl[, c("term", setdiff(names(fe_tbl), "term"))]
  write.csv(fe_tbl, "outputs/lmm_fixed_effects.csv", row.names = FALSE)
}

# =====================================================================
# 5. DIAGNOSTIK RESIDUAL (wajib dicek sebelum pelaporan)
# =====================================================================
png("outputs/05_lmm_diagnostics.png", width = 1200, height = 520, res = 150)
par(mfrow = c(1, 2))
plot(
  fitted(m_best), resid(m_best),
  pch = 16, cex = 0.4, col = rgb(0.15, 0.25, 0.45, 0.30),
  xlab = "Fitted Values (µV)",
  ylab = "Residuals (µV)",
  main = "Residuals vs Fitted"
)
abline(h = 0, col = "#B23A48", lwd = 2, lty = 2)

qqnorm(
  resid(m_best),
  pch = 16, cex = 0.4, col = rgb(0.15, 0.25, 0.45, 0.30),
  main = "Normal Q-Q Plot (Residuals)"
)
qqline(resid(m_best), col = "#B23A48", lwd = 2)
par(mfrow = c(1, 1))
dev.off()

cat("\nSelesai! File tersimpan di folder outputs/:\n")
cat("- outputs/lmm_fixed_effects.csv\n")
cat("- outputs/05_lmm_diagnostics.png\n")
if (has_surprisal) {
  cat("- outputs/lmm_subject_estimates.csv\n")
  cat("- outputs/04_lmm_subject_slopes.png\n")
}