import json
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, StratifiedKFold
from sklearn.metrics import accuracy_score, roc_auc_score

rng = np.random.default_rng(42)
# Features: cap diameter (cm), cap colour brightness (0-10, dull brown -> bright red/yellow),
# odor strength (0-10, mild -> foul), gill density (0-10), bruising blue/black (0/1),
# ring on stem (0/1), stem thickness (cm)
# Educational synthetic data only -- never use a model like this to decide what to eat.
archetypes = {
    "Edible":    dict(cap=(8.5, 2.4), bright=(3.2, 1.7), odor=(2.6, 1.6), gill=(5.5, 1.8),
                      bruise=0.18, ring=0.35, stem=(1.8, 0.6)),
    "Poisonous": dict(cap=(7.0, 2.6), bright=(6.8, 1.9), odor=(7.2, 1.8), gill=(4.2, 1.9),
                      bruise=0.72, ring=0.68, stem=(1.3, 0.55)),
}
classes = list(archetypes)
rows, labels = [], []
for ci, cls in enumerate(classes):
    a = archetypes[cls]
    n = 500
    X = np.column_stack([
        rng.normal(*a["cap"], n),
        rng.normal(*a["bright"], n),
        rng.normal(*a["odor"], n),
        rng.normal(*a["gill"], n),
        (rng.random(n) < a["bruise"]).astype(float),
        (rng.random(n) < a["ring"]).astype(float),
        rng.normal(*a["stem"], n),
    ])
    rows.append(X); labels += [ci] * n
X = np.vstack(rows).astype(float)
y = np.array(labels)
lo = np.array([2, 0, 0, 0, 0, 0, 0.3]); hi = np.array([15, 10, 10, 10, 1, 1, 3.5])
X = np.clip(X, lo, hi)
names = ["cap_diameter_cm", "cap_brightness", "odor_strength", "gill_density",
         "bruising", "ring_present", "stem_thickness_cm"]
mu, sd = X.mean(0), X.std(0)
Xs = (X - mu) / sd
model = LogisticRegression(C=1.0, max_iter=1000).fit(Xs, y)
kf = StratifiedKFold(5, shuffle=True, random_state=42)
pred_cv = cross_val_predict(LogisticRegression(C=1.0, max_iter=1000), Xs, y, cv=kf)
proba_cv = cross_val_predict(LogisticRegression(C=1.0, max_iter=1000), Xs, y, cv=kf,
                             method="predict_proba")[:, 1]
acc = float(accuracy_score(y, pred_cv))
auc = float(roc_auc_score(y, proba_cv))
print(f"CV accuracy={acc:.3f} AUC={auc:.3f} baseline=0.500 n={len(y)} classes={classes}")
# Binary logistic regression has one weight row (for Poisonous). Export it as a
# 2-row softmax ([0 weights, learned weights]) so the browser JS stays generic
# and softmax reproduces sklearn's predict_proba exactly.
coef2 = np.vstack([np.zeros(len(names)), model.coef_[0]])
intercept2 = np.array([0.0, model.intercept_[0]])
mj = {"features": names, "classes": classes, "means": mu.tolist(), "stds": sd.tolist(),
      "coef": coef2.tolist(), "intercept": intercept2.tolist(),
      "metrics": {"cv_accuracy": acc, "cv_auc": auc, "baseline_accuracy": 0.5, "n": int(len(y))}}
with open("model.json", "w") as f:
    json.dump(mj, f, indent=1)

def predict_raw(*v):
    v = np.array(v, dtype=float)
    z = (v - mu) / sd
    logits = coef2 @ z + intercept2
    e = np.exp(logits - logits.max())
    return (e / e.sum()).tolist()

samples = [
    [9, 2, 2, 6, 0, 0, 2.0],    # dull brown cap, mild smell, thick stem
    [7, 9, 8, 4, 1, 1, 1.1],    # bright cap, foul odor, bruises, ring
    [8, 4, 4, 5, 0, 1, 1.6],    # in-between, ring but mild
    [6, 7, 6, 3, 1, 0, 1.0],    # bright and bruising, no ring
    [11, 3, 1, 7, 0, 0, 2.4],   # big, dull, dense gills, no odor
]
for s in samples:
    p = predict_raw(*s)
    print(s, "->", classes[int(np.argmax(p))], [round(x, 4) for x in p])
with open("parity_samples.json", "w") as f:
    json.dump([{"inputs": s, "probs": predict_raw(*s)} for s in samples], f, indent=1)
