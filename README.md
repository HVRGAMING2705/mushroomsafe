# MushroomSafe — Mushroom Edibility Classifier

A 2nd-year B.Tech AI/ML project by Vikranth Reddy (Woxsen University).

Logistic regression (C=1.0) on standardized features — cap diameter (2-15 cm), cap colour brightness (0-10), odor strength (0-10), gill density (0-10), bruising (0/1), ring present (0/1), stem thickness (0.3-3.5 cm) — trained on 1,000 synthetic mushroom records (500 Edible, 500 Poisonous).

- 5-fold CV accuracy: 96.5% (AUC 0.994; coin-flip baseline: 50%)
- Live demo: https://mushroomsafe.vercel.app (runs fully in the browser — no backend)
- `train.py` trains the model and writes `model.json`; `index.html` applies the same weights in JavaScript.

**Educational demo only.** Training data is synthetic, built from common field-guide warning signs (bright cap, foul odor, bruising, stem ring). Never eat a wild mushroom based on this model — real identification needs an expert.
