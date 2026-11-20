library(ggplot2)
library(dplyr)
library(patchwork)

dir.create("results/figures", recursive = TRUE,
           showWarnings = FALSE)

df <- read.csv("results/tables/Mason_position_entropy.csv")

vh <- filter(df, chain == "VH")
vl <- filter(df, chain == "VL")

figure_theme <- theme_classic(base_size = 12) +
    theme(
        plot.title = element_text(face = "bold"),
        axis.title = element_text(face = "bold"),
        axis.text = element_text(color = "black"),
        plot.tag = element_text(face = "bold"),
        panel.grid.major.y = element_line(
            color = "grey90", linewidth = 0.3)
    )

p1 <- ggplot(vh, aes(position, entropy)) +
    geom_col(fill = "#245D48", width = 0.85) +
    scale_x_continuous(breaks = c(1,30,60,90,120)) +
    labs(
        title = "Heavy-chain variable domain",
        x = "VH amino acid position",
        y = "Shannon entropy (bits)"
    ) +
    figure_theme

p2 <- ggplot(vl, aes(position, entropy)) +
    geom_col(fill = "#4677A7", width = 0.85) +
    scale_x_continuous(breaks = c(1,30,60,90,107)) +
    labs(
        title = "Light-chain variable domain",
        x = "VL amino acid position",
        y = "Shannon entropy (bits)"
    ) +
    figure_theme

conservation <- df |>
    mutate(status = ifelse(entropy > 0,
                           "Variable", "Conserved")) |>
    count(chain, status) |>
    group_by(chain) |>
    mutate(percent = 100 * n / sum(n)) |>
    ungroup()

print(conservation)

p3 <- ggplot(conservation,
             aes(chain, percent, fill = status)) +
    geom_col(width = 0.55) +
    scale_fill_manual(values = c(
        "Conserved" = "#B9C8C1",
        "Variable" = "#245D48")) +
    coord_flip() +
    labs(title = "Variable-domain conservation",
         x = NULL, y = "Positions (%)", fill = NULL) +
    figure_theme +
    theme(legend.position = "bottom")

fig <- (p1 / p2 / p3) +
    plot_layout(heights = c(1, 1, 0.8)) +
    plot_annotation(
        title = "Sequence variability in Mason HER2 antibodies",
        subtitle = "11,411 unique positive VH/VL sequence pairs",
        caption = "Raw sequence coordinates; entropy axes differ.",
        tag_levels = "A"
    )

ggsave("results/figures/Mason_sequence_entropy.png",
       fig, width = 8, height = 10, dpi = 300,
       bg = "white")

ggsave("results/figures/Mason_sequence_entropy.pdf",
       fig, width = 8, height = 10,
       bg = "white")

cat("Entropy figures successfully exported.\n")
