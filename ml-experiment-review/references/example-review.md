# Example review (match this style and depth)

Input: a churn-prediction script with a post-outcome feature, scaler fit before the split, depth tuned on the test set, accuracy at 4% churn.

**Verdict:** The 0.991 test accuracy cannot be trusted: a post-churn feature leaks the label, the depth was tuned on the test set, and accuracy is meaningless at 4% churn.

**Critical**

1. **Where:** `# features include 'cancellation_date_filled' (set only after a customer churns)` and `X = df.drop(columns=["churned"])`
   - **Problem:** The post-outcome feature `cancellation_date_filled` stays in X, so the model can read the label directly.
   - **Fix:** `X = df.drop(columns=["churned", "cancellation_date_filled"])`
2. **Where:** `acc = accuracy_score(y_test, model.predict(X_test))` inside `for depth in [3, 5, 10, 20, None]`, selecting by `if acc > best_acc`
   - **Problem:** max_depth is chosen on the test set, so the reported score is optimistically biased.
   - **Fix:** Split off a validation set (or use `GridSearchCV` on the training data) and evaluate on the test set once, at the end.
3. **Where:** `scaler.fit_transform(X)` before `train_test_split(X_scaled, y, test_size=0.2)`
   - **Problem:** The scaler is fit on all rows before the split, so test statistics leak into training.
   - **Fix:** Remove the scaler (a random forest does not need it), or fit it inside a `Pipeline` on the training data only.
4. **Where:** `# 10,000 rows, only 4% churned` and `accuracy_score`
   - **Problem:** A majority-class predictor already scores about 0.96, so accuracy says little about finding churners.
   - **Fix:** Report precision, recall, F1 and PR-AUC for the churn class (`classification_report`, `average_precision_score`).

**Warning**

5. **Where:** `train_test_split(X_scaled, y, test_size=0.2)`
   - **Problem:** The split is not stratified, so the roughly 80 churners in the test set can vary a lot between splits.
   - **Fix:** `train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)`
6. **Where:** The whole script (absent)
   - **Problem:** There is no baseline to compare against.
   - **Fix:** Add `DummyClassifier(strategy="most_frequent")` and a logistic regression, compared on the metrics from finding 4.
7. **Where:** `# Result: test accuracy 0.991, train accuracy 1.000` and `model.predict(X_train)` after the loop
   - **Problem:** The train/test gap points to memorization, and the train score comes from the last loop model (`max_depth=None`), not the best depth.
   - **Fix:** Refit with `best_depth`, then report train and validation scores together. Consider `min_samples_leaf` or `class_weight="balanced"`.
8. **Where:** `RandomForestClassifier(max_depth=depth, n_estimators=500)`, `train_test_split(...)`, and the unpinned imports
   - **Problem:** No seeds are set, library versions are not pinned, and only a single run is reported with no variance.
   - **Fix:** Set `random_state=42` on the split and model, add a `requirements.txt`, and use cross-validation.

**Could not verify:** Whether the rows are time-ordered (which would need a temporal split). Whether `customers.csv` has repeated customer IDs or other post-outcome columns. How the data was collected.

**Next step:** Remove `cancellation_date_filled`, then rerun with a stratified split and report churn-class recall and precision against a majority-class baseline.
