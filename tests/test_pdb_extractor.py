from Bio.PDB import PDBParser
from src.cleaner import export_cleaned_pdb

def test_cleaned_pdb_export(tmp_path):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure(
        "1CA2",
        "input/pdb1ca2.ent"
    )
    output_file = tmp_path / "cleaned.pdb"
    export_cleaned_pdb(
        structure,
        output_file,
        ligand_name="ZN"
    )
    assert output_file.exists()
    cleaned_structure = parser.get_structure(
        "cleaned",
        output_file
    )
    residues = list(cleaned_structure.get_residues())
    # Protein residues must be retained
    assert any(residue.id[0] == " " for residue in residues)
    # Zinc must be retained
    assert any(residue.resname == "ZN" for residue in residues)
    # Water must be excluded
    assert not any(residue.resname in ["HOH", "WAT"] for residue in residues)