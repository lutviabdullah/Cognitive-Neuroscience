# 02_analyze_mmn.R
library(dplyr)
library(tidyr)
library(ggplot2)

eeg_raw <- read.csv("data/oddball_predictive_coding.csv", stringsAsFactors = FALSE)
eeg_raw$condition <- factor(
  eeg_raw$condition,
  levels = c("Standard", "Deviant_Small", "Deviant_Large")
)

# Periksa struktur singkat dataset
str(eeg_raw)

# Hitung rata-rata pra-stimulus per (partisipan, kondisi, trial) lalu kurangkan
eeg_bc <- eeg_raw |>
  group_by(subject_id, condition, trial_id) |>
  mutate(
    baseline_uv = mean(eeg_uv[time_ms >= -100 & time_ms <= 0]),
    eeg_bc_uv   = eeg_uv - baseline_uv
  ) |>
  ungroup()
  # Tahap 1: rata-rata per subjek x kondisi x waktu
subj_erp <- eeg_bc |>
  group_by(subject_id, condition, surprisal, time_ms) |>
  summarise(mean_uv = mean(eeg_bc_uv), .groups = "drop")

# Tahap 2: Grand-average lintas 25 subjek
grand_erp <- subj_erp |>
  group_by(condition, time_ms) |>
  summarise(
    grand_mean = mean(mean_uv),
    se_uv      = sd(mean_uv) / sqrt(n()),
    .groups    = "drop"
  )

# Hitung Difference Waveform (Deviant - Standard) per subjek untuk pita error akurat
diff_wave <- subj_erp |>
  select(subject_id, condition, time_ms, mean_uv) |>
  pivot_wider(names_from = condition, values_from = mean_uv) |>
  mutate(
    MMN_Small = Deviant_Small - Standard,
    MMN_Large = Deviant_Large - Standard
  ) |>
  pivot_longer(
    cols = c(MMN_Small, MMN_Large),
    names_to = "contrast",
    values_to = "diff_uv"
  ) |>
  group_by(contrast, time_ms) |>
  summarise(
    mean_diff = mean(diff_uv),
    se_diff   = sd(diff_uv) / sqrt(n()),
    .groups   = "drop"
  )
  # Rata-rata amplitudo per subjek & kondisi di jendela MMN (130 - 220 ms)
mmn_window <- eeg_bc |>
  filter(time_ms >= 130, time_ms <= 220) |>
  group_by(subject_id, condition, surprisal) |>
  summarise(mean_uv = mean(eeg_bc_uv), .groups = "drop")

mmn_wide <- mmn_window |>
  select(subject_id, condition, mean_uv) |>
  pivot_wider(names_from = condition, values_from = mean_uv) |>
  mutate(
    diff_small = Deviant_Small - Standard,
    diff_large = Deviant_Large - Standard
  )

# 1) Uji Paired t-test: Deviant vs Standard
t_small <- t.test(mmn_wide$Deviant_Small, mmn_wide$Standard, paired = TRUE)
t_large <- t.test(mmn_wide$Deviant_Large, mmn_wide$Standard, paired = TRUE)
d_small <- mean(mmn_wide$diff_small) / sd(mmn_wide$diff_small)
d_large <- mean(mmn_wide$diff_large) / sd(mmn_wide$diff_large)

cat("\n--- Hasil Uji MMN (130-220 ms) ---\n")
cat(sprintf("Deviant_Small vs Standard: t = %.2f, p = %.2e, Cohen's d = %.2f\n",
            t_small$statistic, t_small$p.value, d_small))
cat(sprintf("Deviant_Large vs Standard: t = %.2f, p = %.2e, Cohen's d = %.2f\n",
            t_large$statistic, t_large$p.value, d_large))

# 2) Uji linier sederhana: apakah surprisal memprediksi besarnya defleksi negatif?
model_pc <- lm(mean_uv ~ surprisal, data = mmn_window)
print(summary(model_pc))# Plot 1: Grand-Average ERP Waveforms
p_erp <- ggplot(grand_erp, aes(x = time_ms, y = grand_mean, color = condition, fill = condition)) +
  annotate("rect", xmin = 130, xmax = 220, ymin = -Inf, ymax = Inf,
           alpha = 0.12, fill = "grey50") +
  geom_vline(xintercept = 0, linetype = "dashed", color = "grey40") +
  geom_hline(yintercept = 0, color = "grey60", linewidth = 0.4) +
  geom_ribbon(aes(ymin = grand_mean - se_uv, ymax = grand_mean + se_uv),
              alpha = 0.18, color = NA) +
  geom_line(linewidth = 1.0) +
  scale_y_reverse() +
  scale_color_manual(values = c("#B23A48", "#2B6CB0", "#1E3A5F")) +
  scale_fill_manual(values  = c("#B23A48", "#2B6CB0", "#1E3A5F")) +
  labs(
    title    = "Grand-Average ERP pada Paradigma Auditory Oddball",
    subtitle = "Area abu-abu: jendela Mismatch Negativity (130-220 ms); negatif ke atas",
    x = "Waktu relatif terhadap stimulus (ms)",
    y = "Amplitudo EEG (µV)",
    color = "Kondisi", fill = "Kondisi"
  ) +
  theme_minimal(base_size = 12)

ggsave("outputs/01_erp_waveforms.png", p_erp, width = 9, height = 5, dpi = 300)

# Plot 2: Difference Waveform (MMN murni)
p_diff <- ggplot(diff_wave, aes(x = time_ms, y = mean_diff, color = contrast, fill = contrast)) +
  annotate("rect", xmin = 130, xmax = 220, ymin = -Inf, ymax = Inf,
           alpha = 0.12, fill = "grey50") +
  geom_vline(xintercept = 0, linetype = "dashed", color = "grey40") +
  geom_hline(yintercept = 0, color = "grey60", linewidth = 0.4) +
  geom_ribbon(aes(ymin = mean_diff - se_diff, ymax = mean_diff + se_diff),
              alpha = 0.2, color = NA) +
  geom_line(linewidth = 1.1) +
  scale_y_reverse() +
  scale_color_manual(values = c("#D97706", "#111827")) +
  scale_fill_manual(values  = c("#D97706", "#111827")) +
  labs(
    title    = "Difference Waveform (Deviant - Standard): Sinyal Prediction Error",
    subtitle = "Puncak MMN lebih tajam muncul pada deviasi besar (~170 ms)",
    x = "Waktu (ms)",
    y = "Selisih Amplitudo (µV)",
    color = "Kontras", fill = "Kontras"
  ) +
  theme_minimal(base_size = 12)

ggsave("outputs/02_difference_wave.png", p_diff, width = 9, height = 5, dpi = 300)

# Plot 3: Hubungan Surprisal (-log2 P) terhadap Amplitudo MMN
surprisal_summary <- mmn_window |>
  group_by(condition, surprisal) |>
  summarise(
    mean_amp = mean(mean_uv),
    se_amp   = sd(mean_uv) / sqrt(n()),
    .groups  = "drop"
  )

p_pc <- ggplot(mmn_window, aes(x = surprisal, y = mean_uv)) +
  geom_jitter(aes(color = condition), width = 0.08, alpha = 0.45, size = 2) +
  geom_smooth(method = "lm", se = TRUE, color = "#1F2937", linewidth = 0.9) +
  geom_errorbar(
    data = surprisal_summary,
    aes(x = surprisal, y = mean_amp, ymin = mean_amp - se_amp, ymax = mean_amp + se_amp),
    width = 0.12, linewidth = 0.7, color = "black", inherit.aes = FALSE
  ) +
  geom_point(
    data = surprisal_summary,
    aes(x = surprisal, y = mean_amp),
    size = 3.2, color = "black", inherit.aes = FALSE
  ) +
  scale_y_reverse() +
  scale_color_manual(values = c("#B23A48", "#2B6CB0", "#1E3A5F")) +
  labs(
    title    = "Uji Predictive Coding: Surprisal vs. Amplitudo Jendela MMN",
    subtitle = "Semakin besar kejutan stimulus (-log2 P), semakin negatif respon korteks",
    x = "Surprisal (bit)",
    y = "Amplitudo Rata-rata 130-220 ms (µV)",
    color = "Kondisi"
  ) +
  theme_minimal(base_size = 12)

ggsave("outputs/03_surprisal_regression.png", p_pc, width = 8, height = 5, dpi = 300)
cat("Semua grafik tersimpan di folder outputs/\n")
