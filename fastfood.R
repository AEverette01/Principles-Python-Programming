suppressPackageStartupMessages(library(tidyverse))
suppressPackageStartupMessages(library(openintro))

fastfood <- openintro::fastfood

# Q1
filtered_q1_items <- fastfood[grep("Burger King|Chick Fil-A", fastfood$restaurant),]
Q1 <- filtered_q1_items[which.max(filtered_q1_items$calories), ]$item
Q1

# Q2
filtered_q2_items <- fastfood[grep("Subway", fastfood$restaurant),]
Q2 <- mean(filtered_q2_items$sugar)
Q2 <- round(Q2, 2)
Q2

# Q3
filtered_q3_items <- fastfood[grep("Taco Bell", fastfood$restaurant),]
Q3 <- mean(filtered_q3_items$calories)
Q3 <- round(Q3, 2)
Q3

# Q4
filtered_q4_df <- cbind.data.frame(fastfood$restaurant, fastfood$item, fastfood$total_fat*fastfood$sugar)
colnames(filtered_q4_df) <- c("restaurant", "item", "fatXsugar")
filtered_q4_df <- filtered_q4_df[order(-filtered_q4_df$fatXsugar),]
filtered_q4_df <- head(filtered_q4_df, 3)
Q4 <- tibble(
  restaurant=as.character(filtered_q4_df$restaurant),
  item=as.character(filtered_q4_df$item),
  fatXsugar=filtered_q4_df$fatXsugar
)
Q4

# Q5
filtered_q5_df <- aggregate(fastfood["sat_fat"], list(fastfood$restaurant), mean)
Q5 <- nrow(filtered_q5_df[filtered_q5_df$sat_fat > 10, ])
Q5

