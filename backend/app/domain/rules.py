BEERS_MEDICATIONS = {
    "amitriptyline": ("High anticholinergic burden", "Avoid in older adults when possible."),
    "diazepam": ("Long-acting benzodiazepine", "Avoid; consider safer sleep or anxiety strategy."),
    "glyburide": ("Prolonged hypoglycemia risk", "Prefer short-acting alternatives."),
    "indomethacin": ("High gastrointestinal and CNS toxicity", "Avoid chronic use in older adults."),
    "nitrofurantoin": ("Pulmonary, hepatic, and neuropathy risk", "Avoid if CrCl is reduced."),
    "diphenhydramine": ("Strong anticholinergic", "Avoid as hypnotic or routine allergy therapy."),
}

INTERACTIONS = {
    frozenset({"warfarin", "amiodarone"}): (
        "Major",
        "Amiodarone can increase warfarin exposure and bleeding risk.",
        "Reduce warfarin dose when appropriate and monitor INR closely.",
    ),
    frozenset({"warfarin", "aspirin"}): (
        "Major",
        "Combined anticoagulant and antiplatelet therapy increases bleeding risk.",
        "Confirm indication and monitor bleeding risk.",
    ),
    frozenset({"simvastatin", "clarithromycin"}): (
        "Contraindicated",
        "CYP3A4 inhibition can raise simvastatin levels and rhabdomyolysis risk.",
        "Hold simvastatin or use a non-interacting antibiotic/statin plan.",
    ),
    frozenset({"lisinopril", "spironolactone"}): (
        "Moderate",
        "Combined RAAS blockade and potassium-sparing therapy can cause hyperkalemia.",
        "Monitor potassium and renal function.",
    ),
    frozenset({"metformin", "contrast media"}): (
        "Moderate",
        "Renal stress can increase lactic acidosis risk in susceptible patients.",
        "Assess renal function and follow contrast protocols.",
    ),
}

ANTICHOLINERGIC_MEDICATIONS = {
    "amitriptyline": 3,
    "diphenhydramine": 3,
    "oxybutynin": 3,
    "paroxetine": 2,
    "quetiapine": 1,
}

THERAPEUTIC_CLASSES = {
    "omeprazole": "ppi",
    "pantoprazole": "ppi",
    "ibuprofen": "nsaid",
    "naproxen": "nsaid",
    "indomethacin": "nsaid",
    "diazepam": "benzodiazepine",
    "lorazepam": "benzodiazepine",
    "alprazolam": "benzodiazepine",
}

