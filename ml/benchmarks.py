BENCHMARKS = [
    {
        "name": "MoleculeNet ESOL",
        "task": "solubility regression",
        "metric": "RMSE",
        "baseline": "DeepChem graph convolution",
    },
    {
        "name": "MoleculeNet Tox21",
        "task": "toxicity classification",
        "metric": "AUROC",
        "baseline": "DeepChem multitask classifier",
    },
    {
        "name": "Drug Discovery Benchmark",
        "task": "virtual screening",
        "metric": "BEDROC",
        "baseline": "molecular fingerprints",
    },
]


def list_benchmarks() -> list[dict[str, str]]:
    return BENCHMARKS

