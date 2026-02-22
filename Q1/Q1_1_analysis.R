# Question 1.1: Estimate Average Treatment Effect of Competitive Test Drive

# Load required libraries
library(dplyr)
library(ri2)

# Load the data
auts <- read.table("auto_field_experiment_drive.tsv", header = TRUE)

# Display first few rows
cat("First few rows of the dataset:\n")
print(head(auts))

cat("\n========================================\n")
cat("SUMMARY STATISTICS\n")
cat("========================================\n\n")

# Summarize data by treatment group
auts.counts <- auts %>%
    group_by(compet_drive) %>%
    summarise(
        p = mean(purchase),
        purchases = sum(purchase),
        n = n()
    )

cat("Purchase summary by treatment group:\n")
cat("(compet_drive: 0 = Control, 1 = Treatment)\n\n")
print(auts.counts)

# Calculate ATE
ate <- auts.counts$p[2] - auts.counts$p[1]
cat(sprintf("\nAverage Treatment Effect (ATE): %.4f (%.2f percentage points)\n", ate, ate*100))

cat("\n========================================\n")
cat("STATISTICAL SIGNIFICANCE TESTS\n")
cat("========================================\n\n")

# Method 1: Two-sample proportion test
cat("Method 1: Two-sample Proportion Test (prop.test)\n")
cat("------------------------------------------------\n")
prop_test_result <- with(auts.counts, prop.test(purchases, n))
print(prop_test_result)

cat("\n========================================\n\n")

# Method 2: Randomization Inference
cat("Method 2: Randomization Inference (ri2 package)\n")
cat("-----------------------------------------------\n")

# Declare the randomization design
design_drive <- declare_ra(N = nrow(auts), m = sum(auts$compet_drive))

# Conduct randomization inference
ri_results <- conduct_ri(
    purchase ~ compet_drive,
    data = auts,
    assignment = "compet_drive",
    declaration = design_drive
)

print(ri_results)

# Save plot
png("Q1_1_ri_plot.png", width = 800, height = 600)
plot(ri_results)
dev.off()
cat("\nRandomization inference plot saved to: Q1_1_ri_plot.png\n")

cat("\n========================================\n")
cat("CONCLUSION\n")
cat("========================================\n")
