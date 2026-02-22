"""
Question 1.1: Estimate Average Treatment Effect of Competitive Test Drive
"""

import pandas as pd
import numpy as np
from scipy import stats

# Load the data
df = pd.read_csv("auto_field_experiment_drive.tsv", sep='\t')

print("=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)
print(f"\nTotal observations: {len(df)}")
print(f"\nColumn names: {list(df.columns)}")
print(f"\nFirst few rows:")
print(df.head(10))

print("\n" + "=" * 60)
print("SUMMARY STATISTICS BY TREATMENT GROUP")
print("=" * 60)

# Summarize by treatment group
summary = df.groupby('compet_drive').agg({
    'purchase': ['mean', 'sum', 'count']
}).round(4)
summary.columns = ['purchase_rate', 'total_purchases', 'n']

print("\n(compet_drive: 0 = Control, 1 = Treatment)")
print(summary)

# Extract values
control_data = df[df['compet_drive'] == 0]
treatment_data = df[df['compet_drive'] == 1]

n_control = len(control_data)
n_treatment = len(treatment_data)
purchases_control = control_data['purchase'].sum()
purchases_treatment = treatment_data['purchase'].sum()
rate_control = purchases_control / n_control
rate_treatment = purchases_treatment / n_treatment

print(f"\nControl Group:")
print(f"  - N: {n_control}")
print(f"  - Purchases: {purchases_control}")
print(f"  - Purchase Rate: {rate_control:.4f} ({rate_control*100:.2f}%)")

print(f"\nTreatment Group:")
print(f"  - N: {n_treatment}")
print(f"  - Purchases: {purchases_treatment}")
print(f"  - Purchase Rate: {rate_treatment:.4f} ({rate_treatment*100:.2f}%)")

# Calculate ATE
ate = rate_treatment - rate_control
print(f"\n" + "=" * 60)
print("AVERAGE TREATMENT EFFECT (ATE)")
print("=" * 60)
print(f"\nATE = P(Treatment) - P(Control)")
print(f"ATE = {rate_treatment:.4f} - {rate_control:.4f}")
print(f"ATE = {ate:.4f}")
print(f"\nThis represents a {ate*100:.2f} percentage point difference.")

print("\n" + "=" * 60)
print("STATISTICAL SIGNIFICANCE TESTS")
print("=" * 60)

# Method 1: Two-sample proportion test (z-test)
print("\nMethod 1: Two-Proportion Z-Test")
print("-" * 40)

# Pooled proportion
p_pooled = (purchases_control + purchases_treatment) / (n_control + n_treatment)

# Standard error
se = np.sqrt(p_pooled * (1 - p_pooled) * (1/n_control + 1/n_treatment))

# Z-statistic
z_stat = ate / se

# Two-tailed p-value
p_value_z = 2 * (1 - stats.norm.cdf(abs(z_stat)))

print(f"Pooled proportion: {p_pooled:.4f}")
print(f"Standard error: {se:.4f}")
print(f"Z-statistic: {z_stat:.4f}")
print(f"P-value (two-tailed): {p_value_z:.6f}")

# 95% Confidence Interval
z_critical = stats.norm.ppf(0.975)
ci_lower = ate - z_critical * se
ci_upper = ate + z_critical * se
print(f"95% CI: [{ci_lower:.4f}, {ci_upper:.4f}]")

# Method 2: Chi-square test
print("\n\nMethod 2: Chi-Square Test")
print("-" * 40)

contingency_table = np.array([
    [purchases_control, n_control - purchases_control],
    [purchases_treatment, n_treatment - purchases_treatment]
])

chi2, p_value_chi2, dof, expected = stats.chi2_contingency(contingency_table)

print(f"Contingency table:")
print(f"                  Purchase    No Purchase")
print(f"Control:          {purchases_control:>8}    {n_control - purchases_control:>11}")
print(f"Treatment:        {purchases_treatment:>8}    {n_treatment - purchases_treatment:>11}")
print(f"\nChi-square statistic: {chi2:.4f}")
print(f"Degrees of freedom: {dof}")
print(f"P-value: {p_value_chi2:.6f}")

# Method 3: Fisher's Exact Test (good for smaller samples)
print("\n\nMethod 3: Fisher's Exact Test")
print("-" * 40)
oddsratio, p_value_fisher = stats.fisher_exact(contingency_table)
print(f"Odds ratio: {oddsratio:.4f}")
print(f"P-value: {p_value_fisher:.6f}")

# Method 4: Two-sample t-test
print("\n\nMethod 4: Two-Sample T-Test")
print("-" * 40)
t_stat, p_value_t = stats.ttest_ind(treatment_data['purchase'], control_data['purchase'])
print(f"T-statistic: {t_stat:.4f}")
print(f"P-value (two-tailed): {p_value_t:.6f}")

print("\n" + "=" * 60)
print("CONCLUSION")
print("=" * 60)

alpha = 0.05
print(f"\nSignificance level: α = {alpha}")

print(f"\n1. Average Treatment Effect (ATE):")
print(f"   The competitive test drive treatment increases the probability of purchase")
print(f"   by {ate:.4f} ({ate*100:.2f} percentage points).")
print(f"   From {rate_control*100:.2f}% (control) to {rate_treatment*100:.2f}% (treatment).")

print(f"\n2. Statistical Significance:")
if p_value_z < alpha:
    print(f"   YES - The effect IS statistically significant at α = {alpha}")
    print(f"   Z-test p-value: {p_value_z:.6f} < {alpha}")
else:
    print(f"   NO - The effect is NOT statistically significant at α = {alpha}")
    print(f"   Z-test p-value: {p_value_z:.6f} >= {alpha}")

print(f"\n3. Interpretation:")
print(f"   The p-value of {p_value_z:.6f} means that if the treatment had no effect,")
print(f"   we would observe a difference this large (or larger) only {p_value_z*100:.2f}% of the time")
print(f"   by random chance alone.")

if p_value_z < alpha:
    print(f"\n   Since {p_value_z:.6f} < {alpha}, we REJECT the null hypothesis that")
    print(f"   there is no treatment effect. We conclude that the competitive test drive")
    print(f"   treatment has a statistically significant positive effect on purchase probability.")
else:
    print(f"\n   Since {p_value_z:.6f} >= {alpha}, we FAIL TO REJECT the null hypothesis.")
    print(f"   We cannot conclude that the treatment has a statistically significant effect.")

print("\n" + "=" * 60)
