library(ggplot2)
library(dplyr)
library(patchwork)

df <- read.csv(
  "results/tables/HER2_IMGT_CDR_annotations.csv"
)

dir.create(
  "results/figures",
  recursive = TRUE,
  showWarnings = FALSE
)

df <- df |>
  mutate(
    domain = factor(domain, levels = c("VH", "VL")),
    source = recode(
      source,
      "Mason_Alchemab" = "Mason",
      "SAbDab2" = "SAbDab2"
    )
  )

print(df |>
  group_by(source, domain) |>
  summarise(
    n = n(),
    mean_length = mean(CDR3_length),
    min_length = min(CDR3_length),
    max_length = max(CDR3_length),
    .groups = "drop"
  ))

p1 <- ggplot(
  df,
  aes(x = domain, y = CDR3_length, fill = source)
) +
  geom_boxplot(
    width = 0.55,
    position = position_dodge(width = 0.7),
    outlier.shape = NA
  ) +
  geom_jitter(
    aes(color = source),
    width = 0.12,
    alpha = 0.55,
    size = 1.8
  ) +
  labs(
    title = "CDR3 length distributions",
    x = "Antibody variable domain",
    y = "CDR3 length (amino acids)",
    fill = "Dataset",
    color = "Dataset"
  )

p1 <- p1 +
  scale_fill_manual(
    values = c("Mason" = "#245D48",
               "SAbDab2" = "#4677A7")
  ) +
  scale_color_manual(
    values = c("Mason" = "#245D48",
               "SAbDab2" = "#4677A7")
  ) +
  theme_classic(base_size = 14) +
  theme(
    plot.title = element_text(face = "bold"),
    legend.position = "bottom"
  )

ggsave(
  "results/figures/HER2_CDR3_lengths.png",
  p1, width = 8, height = 6, dpi = 300,
  bg = "white"
)

ggsave(
  "results/figures/HER2_CDR3_lengths.pdf",
  p1, width = 8, height = 6,
  bg = "white"
)

cat("Figure 2 exported successfully.\n")
