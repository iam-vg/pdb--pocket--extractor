from Bio.PDB import PDBParser
from src.cleaner import find_pocket_residues


def create_test_pdb():
    pdb_content = """\
ATOM      1  CA  ALA A   1       2.000   0.000   0.000  1.00 20.00           C
ATOM      2  CA  GLY A   2      12.000   0.000   0.000  1.00 20.00           C
HETATM    3 ZN    ZN A 101       0.000   0.000   0.000  1.00 20.00          ZN
HETATM    4 ZN    ZN A 102      10.000   0.000   0.000  1.00 20.00          ZN
END
"""

    with open("tests/multiple_ligands.pdb", "w") as file:
        file.write(pdb_content)


def test_multiple_zinc_ligands():
    create_test_pdb()

    parser = PDBParser(QUIET=True)

    structure = parser.get_structure(
        "test",
        "tests/multiple_ligands.pdb"
    )

    pocket = find_pocket_residues(
        structure,
        ligand_name="ZN",
        radius=5.0,
        chain_id="A"
    )

    residue_numbers = [
        residue["residue_number"]
        for residue in pocket
    ]

    assert 1 in residue_numbers
    assert 2 in residue_numbers
    assert len(residue_numbers) == 2

def test_residue_not_duplicated():
    create_test_pdb()

    parser = PDBParser(QUIET=True)

    structure = parser.get_structure(
        "test",
        "tests/multiple_ligands.pdb"
    )

    pocket = find_pocket_residues(
        structure,
        ligand_name="ZN",
        radius=15.0,
        chain_id="A"
    )

    residue_numbers = [
        residue["residue_number"]
        for residue in pocket
    ]

    assert len(residue_numbers) == len(set(residue_numbers))

def test_multiple_models():
    pdb_content = """\
MODEL        1
ATOM      1  CA  ALA A   1       2.000   0.000   0.000  1.00 20.00           C
HETATM    2 ZN    ZN A 101       0.000   0.000   0.000  1.00 20.00          ZN
ENDMDL
MODEL        2
ATOM      3  CA  GLY A   1       4.000   0.000   0.000  1.00 20.00           C
HETATM    4 ZN    ZN A 101       0.000   0.000   0.000  1.00 20.00          ZN
ENDMDL
END
"""

    with open("tests/multiple_models.pdb", "w") as file:
        file.write(pdb_content)

    parser = PDBParser(QUIET=True)

    structure = parser.get_structure(
        "models",
        "tests/multiple_models.pdb"
    )

    pocket = find_pocket_residues(
        structure,
        ligand_name="ZN",
        radius=5.0,
        chain_id="A"
    )

    assert len(pocket) == 2
    assert pocket[0]["model_id"] == 0
    assert pocket[1]["model_id"] == 1

def test_highest_occupancy_altloc():
    pdb_content = """\
ATOM      1  CA AALA A   1       2.000   0.000   0.000  0.60 20.00           C
ATOM      2  CA BALA A   1      20.000   0.000   0.000  0.40 20.00           C
HETATM    3 ZN    ZN A 101       0.000   0.000   0.000  1.00 20.00          ZN
END
"""

    with open("tests/alternate_location.pdb", "w") as file:
        file.write(pdb_content)

    parser = PDBParser(QUIET=True)

    structure = parser.get_structure(
        "altloc",
        "tests/alternate_location.pdb"
    )

    pocket = find_pocket_residues(
        structure,
        ligand_name="ZN",
        radius=5.0,
        chain_id="A"
    )

    assert len(pocket) == 1
    assert pocket[0]["residue_number"] == 1
    assert pocket[0]["minimum_distance"] == 2.0