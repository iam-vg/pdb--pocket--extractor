from Bio.PDB import PDBParser
from src.cleaner import (
    find_pocket_residues,
    create_extraction_summary
)


def test_extraction_summary(tmp_path):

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

    output_file = tmp_path / "summary.txt"

    create_extraction_summary(
        input_file="input/pdb1ca2.ent",
        ligand_name="ZN",
        radius=5.0,
        pocket_residues=pocket,
        output_path=output_file
    )

    assert output_file.exists()

    content = output_file.read_text(encoding="utf-8")

    assert "PDB POCKET EXTRACTION SUMMARY" in content
    assert "Target ligand: ZN" in content
    assert "Pocket residues found: 5" in content
    assert "HIS" in content