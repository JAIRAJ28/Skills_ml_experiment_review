import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("customers.csv")  # 10,000 rows, only 4% churned
df = df.drop_duplicates(subset=None)

# features include 'cancellation_date_filled' (set only after a customer churns)
X = df.drop(columns=["churned"])
y = df["churned"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2)

best_acc, best_depth = 0, None
for depth in [3, 5, 10, 20, None]:
    model = RandomForestClassifier(max_depth=depth, n_estimators=500)
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    if acc > best_acc:
        best_acc, best_depth = acc, depth

print(f"Best test accuracy: {best_acc:.3f} (max_depth={best_depth})")
print(f"Train accuracy: {accuracy_score(y_train, model.predict(X_train)):.3f}")
# Result: test accuracy 0.991, train accuracy 1.000
