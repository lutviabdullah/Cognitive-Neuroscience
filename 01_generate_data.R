# 01_generate_data.R
set.seed(2026)

dir.create("data", showWarnings = FALSE)
dir.create("outputs", showWarnings = FALSE)

n_subjects <- 25
time_ms <- seq(-100, 500, by = 10) # 61 titik waktu per trial

# Spesifikasi paradigma Oddball & surprisal Shannon (-log2(P))
cond_specs <- data.frame(
  condition = c("Standard", "Deviant_Small", "Deviant_Large"),
  prob      = c(0.80, 0.15, 0.05),
  n_trials  = c(160, 30, 10),
  mmn_amp   = c(0.0, -2.2, -4.5) # mikrovolt (µV), defleksi negatif MMN
)
cond_specs$surprisal <- round(-log2(cond_specs$prob), 3)

# Generator gelombang ERP: N1 (~100 ms), P2 (~180 ms), MMN (~170 ms)
build_erp <- function(t, mmn_amp, subj_offset, noise_sd = 1.8) {
  n1    <- -2.5 * exp(-((t - 100)^2) / (2 * 22^2))
  p2    <-  2.0 * exp(-((t - 180)^2) / (2 * 30^2))
  mmn   <- mmn_amp * exp(-((t - 170)^2) / (2 * 35^2))
  noise <- rnorm(length(t), mean = 0, sd = noise_sd)
  n1 + p2 + mmn + subj_offset + noise
}

total_trials <- n_subjects * sum(cond_specs$n_trials)
rows <- vector("list", total_trials)
idx <- 1

for (s in seq_len(n_subjects)) {
  subj_base <- rnorm(1, mean = 0.0, sd = 1.2)
  subj_gain <- rnorm(1, mean = 1.0, sd = 0.25)

  for (k in seq_len(nrow(cond_specs))) {
    c_row <- cond_specs[k, ]
    for (tr in seq_len(c_row$n_trials)) {
      amp <- build_erp(
        t = time_ms,
        mmn_amp = c_row$mmn_amp * subj_gain,
        subj_offset = subj_base + rnorm(1, 0, 0.5),
        noise_sd = 1.8
      )
      rows[[idx]] <- data.frame(
        subject_id = sprintf("S%02d", s),
        trial_id   = tr,
        condition  = c_row$condition,
        prob       = c_row$prob,
        surprisal  = c_row$surprisal,
        time_ms    = time_ms,
        eeg_uv     = round(amp, 4)
      )
      idx <- idx + 1
    }
  }
}

eeg_data <- do.call(rbind, rows)
write.csv(eeg_data, "data/oddball_predictive_coding.csv", row.names = FALSE)
cat("Selesai! Dimensi dataset:", nrow(eeg_data), "baris x", ncol(eeg_data), "kolom\n")