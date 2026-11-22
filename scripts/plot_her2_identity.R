library(ggplot2)
library(dplyr)
library(patchwork)

outdir <- "results/figures"
dir.create(outdir, recursive = TRUE, showWarnings = FALSE)

metadata <- read.csv(
  "data/processed/candidates/HER2_public_candidates.csv"
)

make_heatmap <- function(domain) {
  path <- paste0(
    "results/tables/HER2_", domain,
    "_identity_matrix.csv"
  )

  mat <- read.csv(path, row.names = 1, check.names = FALSE)
  mat <- as.matrix(mat)

  ids <- metadata$candidate_id[
    metadata$candidate_id %in% rownames(mat)
  ]

  source <- metadata$source[
    match(ids, metadata$candidate_id)
  ]

  ids <- ids[order(source, ids)]
  mat <- mat[ids, ids, drop = FALSE]

  plot_df <- as.data.frame(as.table(mat))
  names(plot_df) <- c("candidate_x", "candidate_y", "identity")

  plot_df$candidate_x <- factor(
    plot_df$candidate_x, levels = ids
  )
  plot_df$candidate_y <- factor(
    plot_df$candidate_y, levels = rev(ids)
  )

  boundary <- sum(
    metadata$source[
      match(ids, metadata$candidate_id)
    ] == "Mason_Alchemab"
  ) + 0.5

  ggplot(plot_df, aes(
    x = candidate_x,
    y = candidate_y,
    fill = identity
  )) +
    geom_tile() +
    scale_fill_gradient(
      low = "#EFF6FF",
      high = "#102A63",
      limits = c(0, 100),
      name = "Identity (%)" 
    ) +
    geom_vline(
      xintercept = boundary,
      color = "white",
      linewidth = 0.8
    ) +
    geom_hline(
      yintercept = length(ids) - boundary + 1,
      color = "white",
      linewidth = 0.8
    ) +
    labs(
      title = paste0(domain, " sequence identity"),
      x = NULL,
      y = NULL
    ) +
    theme_minimal(base_size = 12) +
    theme(
      axis.text = element_blank(),
      axis.ticks = element_blank(),
      panel.grid = element_blank(),
      plot.title = element_text(face = "bold")
    ) +
    coord_equal()
}

p_vh <- make_heatmap("VH")
p_vl <- make_heatmap("VL")

combined <- p_vh + p_vl +
  plot_annotation(
    title = "Sequence similarity among HER2-binding antibodies",
    subtitle = "Pairwise amino acid identity from MAFFT alignments"
  )

ggsave(
  file.path(outdir, "HER2_sequence_identity_heatmaps.png"),
  combined,
  width = 13,
  height = 7,
  dpi = 300,
  bg = "white"
)

ggsave(
  file.path(outdir, "HER2_sequence_identity_heatmaps.pdf"),
  combined,
  width = 13,
  height = 7,
  bg = "white"
)

cat("Figure 3 exported successfully.\n")
