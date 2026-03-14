# Code Review: Bugs & Improvement Opportunities

Review of the 3 analysis files:
1. `Q1/Q1_1_analysis.py`
2. `Q1/Q1_1_analysis.R`
3. `Q1/Assignment 1 Part 1 notes.Rmd` + `Q2/Assignment 1 Part 2 notes.Rmd`

---

## Bugs

### BUG 1: `Q1_1_analysis.py` — Hardcoded file path assumes working directory
**File:** `Q1/Q1_1_analysis.py:10`
```python
df = pd.read_csv("auto_field_experiment_drive.tsv", sep='\t')
```
Uses a relative path with no error handling. Will crash with a `FileNotFoundError` if run from the repo root instead of the `Q1/` directory.

**Fix:** Use `pathlib` or `os.path` relative to `__file__`:
```python
from pathlib import Path
data_dir = Path(__file__).parent
df = pd.read_csv(data_dir / "auto_field_experiment_drive.tsv", sep='\t')
```

### BUG 2: `Q1_1_analysis.py` — Chi-square test without Yates' correction mismatch
**File:** `Q1/Q1_1_analysis.py:104`
```python
chi2, p_value_chi2, dof, expected = stats.chi2_contingency(contingency_table)
```
`scipy.stats.chi2_contingency` applies Yates' continuity correction by default. This is inconsistent with the Z-test on line 79 which does **not** use a continuity correction. The two tests should agree (chi-square ≈ z² for 2×2 tables) but they won't match here due to this inconsistency.

**Fix:** Either add `correction=False` to `chi2_contingency`, or apply continuity correction to the Z-test as well. Be explicit about the choice.

### BUG 3: `Q1_1_analysis.py` — Confidence interval uses wrong standard error
**File:** `Q1/Q1_1_analysis.py:91-93`
```python
ci_lower = ate - z_critical * se
ci_upper = ate + z_critical * se
```
The CI is computed using `se` from the **pooled** proportion (line 76), which is the standard error under H₀. Confidence intervals should use the **unpooled** standard error (separate proportions for each group):
```python
se_unpooled = np.sqrt(rate_control*(1-rate_control)/n_control + rate_treatment*(1-rate_treatment)/n_treatment)
```
The pooled SE is correct for hypothesis testing but incorrect for confidence intervals.

### BUG 4: `Q1_1_analysis.R` — ATE relies on row ordering assumption
**File:** `Q1/Q1_1_analysis.R:32`
```r
ate <- auts.counts$p[2] - auts.counts$p[1]
```
This assumes `group_by(compet_drive)` always puts control (0) first and treatment (1) second. While `dplyr` does sort by default, this is fragile. If the data had different coding or factor levels, the ATE sign could flip silently.

**Fix:** Filter explicitly:
```r
ate <- auts.counts$p[auts.counts$compet_drive == 1] - auts.counts$p[auts.counts$compet_drive == 0]
```

### BUG 5: `Assignment 1 Part 1 notes.Rmd` — Variable name collision / overwrite
**File:** `Q1/Assignment 1 Part 1 notes.Rmd:111`
```r
auts.counts <- auts_adv %>%
    group_by(compet_advisor) %>% ...
```
The variable `auts.counts` is reused from the earlier `compet_drive` analysis (line 47). This silently overwrites the previous results. If a student re-runs cells out of order or references `auts.counts` later thinking it still holds drive data, they'll get wrong results.

**Fix:** Use distinct variable names: `auts_drive_counts` and `auts_adv_counts`.

### BUG 6: `Assignment 1 Part 2 notes.Rmd` — Incomplete analysis (missing answers to assignment questions)
**File:** `Q2/Assignment 1 Part 2 notes.Rmd`
The notebook computes `mean()` and `sd()` for `likes` and `mobile_likes` but never actually calls `power.t.test()` for the Facebook data. The assignment asks for:
- Q2.1a: Sample size for ATE=1 mobile like at 90% power — **not computed**
- Q2.1b: Power for overall likes at same N — **not computed**
- Q2.2: Difference score analysis — **not computed**

The notebook essentially stops after computing descriptive statistics.

---

## Improvement Opportunities

### IMP 1: `Q1_1_analysis.py` — Missing analysis for Questions 1.2, 1.3, and 1.4
The Python script only covers Q1.1 (test drive → purchase). The assignment also asks for:
- **Q1.2**: Competitive advisor → purchase (using `auto_field_experiment_adv.tsv`)
- **Q1.3**: Test drive → trust (difference between `trust` and `trust_pre`)
- **Q1.4**: ROI calculation (profit margin 9%, avg price $28,400)

These should either be added to this script or created as separate scripts.

### IMP 2: `Q1_1_analysis.py` — Redundant statistical tests
Four different significance tests are run (Z-test, Chi-square, Fisher's exact, t-test) that all test the same hypothesis. For a binary outcome with these sample sizes, the Z-test and prop.test are the standard approaches. The t-test on a binary variable is valid but unconventional. Fisher's exact is unnecessary given N=319. Recommend keeping Z-test + one robustness check, and explaining **why** each test is included.

### IMP 3: `Q1_1_analysis.R` — No conclusion text
**File:** `Q1/Q1_1_analysis.R:70-72`
The script prints a "CONCLUSION" header but never prints any actual conclusion text interpreting the results. Compare with the Python version which has a full interpretation block.

### IMP 4: `Assignment 1 Part 1 notes.Rmd` — Missing Q1.3 (trust analysis) and Q1.4 (ROI)
The Rmd covers Q1.1 and Q1.2 but does not address:
- Q1.3: Treatment effect on trust (using `trust_pre` and `trust` columns)
- Q1.4: ROI analysis of test drive program

### IMP 5: `Assignment 1 Part 1 notes.Rmd` — Unused library imports
**File:** `Q1/Assignment 1 Part 1 notes.Rmd:18-19`
```r
library(haven)
library(Hmisc)
library(digest)
```
These libraries are loaded but never used in the notebook. They add startup time and may cause installation issues for others.

### IMP 6: `Assignment 1 Part 2 notes.Rmd` — Missing power.t.test calls for Facebook data
The notebook demonstrates `power.t.test` with toy examples but never applies it to the actual Facebook data that was loaded. The natural next step:
```r
power.t.test(delta = 1, sd = sd(pf$mobile_likes), power = 0.9)
```

### IMP 7: `Assignment 1 Part 2 notes.Rmd` — No difference-score analysis
Q2.2 asks about using `mobile_likes_post - mobile_likes` as the outcome. The notebook never computes this difference or its standard deviation, which would show a significant power improvement due to reduced variance.

### IMP 8: General — No `.R` or `.py` script for Part 2
Part 2 only has the Rmd notebook with incomplete analysis. A standalone script (like `Q1_1_analysis.py` or `Q1_1_analysis.R`) would make it easier to run and verify results.

### IMP 9: `Q1_1_analysis.py` — No balance/randomization check
Before estimating treatment effects, it's good practice to verify that treatment and control groups are balanced on pre-treatment covariates (`own_brand_pre`, `own_other_US_pre`, `own_JP_pre`, `purchase_pre`, `trust_pre`). None of the scripts do this.

---

## Summary

| # | Type | File | Severity | Description |
|---|------|------|----------|-------------|
| B1 | Bug | Q1_1_analysis.py | Medium | Relative path breaks if run from wrong directory |
| B2 | Bug | Q1_1_analysis.py | Low | Chi-square correction inconsistent with Z-test |
| B3 | Bug | Q1_1_analysis.py | Medium | CI uses pooled SE instead of unpooled SE |
| B4 | Bug | Q1_1_analysis.R | Low | ATE computation assumes row ordering |
| B5 | Bug | Part 1 notes.Rmd | Medium | Variable name collision across sections |
| B6 | Bug | Part 2 notes.Rmd | High | Missing core analysis (power calcs not done) |
| I1 | Improvement | Q1_1_analysis.py | High | Missing Q1.2, Q1.3, Q1.4 |
| I2 | Improvement | Q1_1_analysis.py | Low | Redundant statistical tests |
| I3 | Improvement | Q1_1_analysis.R | Low | Empty conclusion section |
| I4 | Improvement | Part 1 notes.Rmd | High | Missing Q1.3, Q1.4 |
| I5 | Improvement | Part 1 notes.Rmd | Low | Unused library imports |
| I6 | Improvement | Part 2 notes.Rmd | High | power.t.test not applied to Facebook data |
| I7 | Improvement | Part 2 notes.Rmd | High | No difference-score analysis |
| I8 | Improvement | General | Medium | No standalone script for Part 2 |
| I9 | Improvement | Q1_1_analysis.py | Medium | No covariate balance check |
