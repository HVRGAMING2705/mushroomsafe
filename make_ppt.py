import json, sys
from pptx import Presentation
from pptx.util import Inches, Pt
DOMAIN = sys.argv[1] if len(sys.argv) > 1 else "mushroomsafe.vercel.app"
met = json.load(open("model.json"))["metrics"]
acc = met["cv_accuracy"]; auc = met["cv_auc"]
prs = Presentation(); prs.slide_width = Inches(13.33); prs.slide_height = Inches(7.5)
def add(title, lines):
    s = prs.slides.add_slide(prs.slide_layouts[1])
    s.shapes.title.text = title
    tf = s.placeholders[1].text_frame; tf.word_wrap = True
    for j, ln in enumerate(lines):
        p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
        p.text = ln; p.font.size = Pt(20); p.space_after = Pt(10)
add("MushroomSafe — Mushroom Edibility Classifier", ["An AI/ML project by Vikranth Reddy", "B.Tech CSE (AI & ML), 2nd Year — Woxsen University", "A model that classifies a mushroom as Edible or Poisonous — from cap size and colour, odor, gills, bruising, stem ring and stem thickness"])
add("The Problem", ["Wild mushrooms look alike, but some are deadly — field guides list warning signs most people never learn", "Bright caps, foul odor, blue-black bruising and a ring on the stem are classic red flags", "Can a small, explainable model learn those patterns and flag the risky ones?", "Educational demo only: synthetic data, never a reason to eat a wild mushroom"])
add("The Solution — MushroomSafe", ["Enter 7 inputs: cap diameter, cap brightness, odor strength, gill density, bruising, ring, stem thickness", "The model returns Edible / Poisonous with a confidence for each class", "Dull, mild and sturdy -> Edible pattern; bright, foul and bruising -> Poisonous pattern", "Runs fully in the browser — no backend, no waiting"])
add("Tech Stack", ["Python + scikit-learn: synthetic data generation and model training", "Logistic regression (C = 1.0) on 7 standardised features", "HTML, CSS and vanilla JavaScript for the interactive demo", "GitHub for source control, Vercel for free hosting"])
add("Architecture", ["Dataset: 1,000 synthetic mushroom records, 500 per class, built from field-guide warning signs", "Inputs -> standardisation -> one learned score -> sigmoid probability", "model.json ships with the site; JavaScript applies the same formula", "Training script: train.py; site generator: gen_site.py"])
add("Live Demo", ["Try it: describe a mushroom, then press Classify Mushroom", "Dull and mild — brightness 2, odor 2, thick stem -> Edible", "Bright and foul — brightness 9, odor 8, bruises, ring -> Poisonous", "In-between — moderate colour and odor, ring present -> model weighs every signal", f"Demo: https://{DOMAIN}"])
add("Results", [f"5-fold cross-validation accuracy: {acc*100:.1f}% (AUC {auc:.3f})", "vs a 50% coin-flip baseline — about 1.9x better", "Odor strength, cap brightness and bruising carry the biggest weights", "Browser demo matches Python probabilities exactly on all test samples"])
add("Future Scope", ["Train on the real UCI Mushroom dataset (8,124 labelled specimens)", "Photo input: estimate cap colour and size from a phone picture", "Add spore-print colour and habitat features", "Uncertainty warning when the model is near 50/50 — ask an expert"])
add("Thank You", ["MushroomSafe — Mushroom Edibility Classifier", "Vikranth Reddy, B.Tech CSE (AI & ML), Woxsen University", "Source: github.com/HVRGAMING2705/mushroomsafe", "Questions welcome!"])
prs.save("/home/hatch/workspace/goals/daily-ai-ml-project-factory/files/AIML_MushroomSafe_2026-12-26.pptx")
print("slides:", len(prs.slides._sldIdLst))
