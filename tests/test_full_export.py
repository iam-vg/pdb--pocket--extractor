from Bio.PDB import PDBParser
import pandas as pd

from src.cleaner import (
    find_pocket_residues,
    export_pocket_csv,
    export_cleaned_pdb,
    create_extraction_summary
)


def test_full_export_pipeline(tmp_path):

    parser = PDBParser(QUIET=True)

    structure = parser.get_structure(
        "1CA2",
        "input/pdb1ca2.ent"
    )

    pocket = find_pocket_residues(
        structure,
        ligand_name="ZN",
        radius=5.0
    )

    csv_file = tmp_path / "pocket.csv"
    pdb_file = tmp_path / "cleaned.pdb"
    txt_file = tmp_path / "summary.txt"

    export_pocket_csv(pocket, csv_file)
    export_cleaned_pdb(structure, pdb_file, "ZN")

    create_extraction_summary(
        "input/pdb1ca2.ent",
        "ZN",
        5.0,
        pocket,
        txt_file
    )

    # Validate CSV
    df = pd.read_csv(csv_file)
    assert len(df) == len(pocket)

    # Validate cleaned PDB
    cleaned = parser.get_structure("cleaned", pdb_file)
    residues = list(cleaned.get_residues())

    assert any(r.resname == "ZN" for r in residues)

    # Validate TXT summary
    content = txt_file.read_text(encoding="utf-8")
    assert f"Pocket residues found: {len(pocket)}" in content