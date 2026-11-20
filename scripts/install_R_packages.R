packages <- c(
    "ggplot2", "dplyr", "tidyr",
    "pheatmap", "patchwork", "ggseqlogo"
)

missing <- packages[
    !sapply(packages, requireNamespace, quietly = TRUE)
]

if (length(missing) > 0) {
    install.packages(missing, repos = "https://cloud.r-project.org")
}
