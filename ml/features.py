from backend.app.services.molecular import molecular_descriptors


def featurize_smiles(smiles: str) -> list[float]:
    descriptors = molecular_descriptors(smiles)
    return [
        descriptors["heavy_atoms"],
        descriptors["hetero_atoms"],
        descriptors["aromatic_tokens"],
        descriptors["halogens"],
        descriptors["ring_closures"],
        descriptors["estimated_logp"],
        descriptors["tpsa_proxy"],
    ]


def transformer_tokens(smiles: str) -> list[str]:
    tokens: list[str] = []
    index = 0
    while index < len(smiles):
        if smiles[index : index + 2] in {"Cl", "Br"}:
            tokens.append(smiles[index : index + 2])
            index += 2
        else:
            tokens.append(smiles[index])
            index += 1
    return tokens

