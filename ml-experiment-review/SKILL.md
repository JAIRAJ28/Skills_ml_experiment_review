---
name: ml-experiment-review
description: Reviews an ML training notebook, script or metrics log for data leakage, bad train/test splits, wrong metrics, missing baselines, reproducibility gaps and overfitting. Use when someone asks to review, audit or sanity-check an ML experiment, or says results look too good, too bad or suspicious.
---

# ML Experiment Review

Review the experiment the user provides (notebook, script, metrics log or pasted code). Report only problems you can point to in the input. Never invent issues; if something can't be verified from what was given, list it under "Could not verify".

## Process

Check in this order, since earlier problems invalidate later results:

1. **Data leakage**
   - Fitting scalers, imputers, encoders, PCA or feature selection before the split
   - Target-derived or post-outcome features
   - Duplicates or near-duplicates across train and test
   - Random split on time-ordered or grouped data (users, patients, sessions)
   - Tuning hyperparameters on the test set
2. **Split design**
   - Missing validation set, or test set used more than once
   - No stratification on imbalanced classes
   - Tiny test set that makes the metric noisy
3. **Metric fit**
   - Accuracy on imbalanced data; no precision, recall, F1, PR-AUC or per-class view
   - Metric doesn't match the business goal or error cost
   - Single run reported with no variance (no CV or multiple seeds)
4. **Baseline**
   - No trivial baseline (majority class, mean, last value) or simple model (logistic or linear regression) to compare against
5. **Overfitting**
   - Large train/validation gap, no early stopping or regularization, model far larger than the data justifies
6. **Reproducibility**
   - Seeds not set (numpy, torch, sklearn, split), library versions unpinned, data version unknown, no saved config

## Output format

Use exactly this structure:

**Verdict:** one sentence on whether the reported results can be trusted.

Number findings continuously across sections (1, 2, 3, ...), not restarting in each section.

**Critical** (invalidates the results): numbered findings.
**Warning** (weakens confidence): numbered findings.
**Nit** (minor): numbered findings.

Each finding has:
- **Where:** the exact code fragment quoted from the input (add a line or cell number only if certain)
- **Problem:** one sentence
- **Fix:** one concrete change, with a short code snippet only if it is 5 lines or fewer

**Could not verify:** things that need information not provided (e.g. how the data was collected).

**Next step:** the single most valuable fix to make first.

For a finished example of the expected style and depth, read `references/example-review.md` in this skill's folder, if you can access it. If not, the format above is enough.

Skip empty severity sections. If nothing is wrong, say so in the verdict and list what you checked.

## Rules

- A finding needs evidence in the input: quote the exact code or number. If a problem is only possible (e.g. "there might be repeated IDs", "data might be time-ordered"), it goes under "Could not verify", never under Critical, Warning or Nit.
- Severity defaults: leakage, tuning on the test set and a metric that hides the failure are Critical. Missing baseline, no stratify, no variance estimate, overfitting signs and reproducibility gaps are Warning. Style or harmless redundancy is Nit.
- Do not flag harmless code (e.g. a default argument written out explicitly).
- Report all missing seeds and unpinned versions as one reproducibility finding, not several.
- Do not rewrite the user's whole code; suggest targeted fixes.
- Do not praise generic good practice; only flag or confirm what matters to the results.
- If a metric looks too good (e.g. accuracy above 0.98 on a hard task), check leakage first.
- Aim for under 450 words unless the input is very large; merge related findings instead of padding.
