from __future__ import annotations

import json
from pathlib import Path

from ml.features import featurize_smiles


def train_reference_model(input_path: Path, output_path: Path) -> dict[str, object]:
    records = json.loads(input_path.read_text(encoding="utf-8"))
    feature_count = len(featurize_smiles(records[0]["smiles"])) if records else 0
    artifact = {
        "model_name": "deterministic-reference-baseline",
        "frameworks_supported": ["pytorch", "tensorflow", "scikit-learn", "xgboost", "lightgbm", "deepchem"],
        "training_records": len(records),
        "feature_count": feature_count,
        "validated_for_clinical_use": False,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(artifact, indent=2), encoding="utf-8")
    return artifact


if __name__ == "__main__":
    train_reference_model(Path("data/sample/compounds.json"), Path("models/reference_model.json"))

