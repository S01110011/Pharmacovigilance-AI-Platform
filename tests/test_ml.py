import json
from pathlib import Path

from ml.benchmarks import list_benchmarks
from ml.features import featurize_smiles, transformer_tokens
from ml.inference import MolecularInferenceAdapter
from ml.train import train_reference_model


def test_featurize_smiles_and_tokenization() -> None:
    features = featurize_smiles("CC(Cl)Br")
    tokens = transformer_tokens("CC(Cl)Br")

    assert len(features) == 7
    assert "Cl" in tokens
    assert "Br" in tokens


def test_inference_adapter_returns_admet_result() -> None:
    result = MolecularInferenceAdapter().predict_admet("CMPD", "CCO")

    assert result.model_name == "deterministic-admet-reference"
    assert 0 <= result.prediction <= 1
    assert 0 <= result.confidence <= 1


def test_train_reference_model_writes_artifact(tmp_path: Path) -> None:
    input_path = tmp_path / "compounds.json"
    output_path = tmp_path / "model.json"
    input_path.write_text(json.dumps([{"compound_id": "A", "smiles": "CCO"}]), encoding="utf-8")

    artifact = train_reference_model(input_path, output_path)

    assert output_path.exists()
    assert artifact["training_records"] == 1
    assert artifact["validated_for_clinical_use"] is False


def test_list_benchmarks_contains_moleculenet() -> None:
    names = {benchmark["name"] for benchmark in list_benchmarks()}

    assert "MoleculeNet ESOL" in names

