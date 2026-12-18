# run_all.R — Execute the full Predictive Coding MMN pipeline in order

required_pkgs <- c("dplyr", "tidyr", "ggplot2", "lme4", "lmerTest")
missing_pkgs <- required_pkgs[!vapply(required_pkgs, requireNamespace, logical(1), quietly = TRUE)]

if (length(missing_pkgs) > 0) {
  stop(
    "Missing required R packages: ", paste(missing_pkgs, collapse = ", "),
    "\nInstall them with:\n",
    sprintf('install.packages(c(%s), repos = "https://cloud.r-project.org")',
            paste(sprintf('"%s"', missing_pkgs), collapse = ", "))
  )
}

source("01_generate_data.R")
source("02_analyze_mmn.R")
source("03_lmm_mmn.R")

writeLines(capture.output(sessionInfo()), "outputs/session_info.txt")
cat("\nPipeline complete. Session details saved to outputs/session_info.txt\n")
