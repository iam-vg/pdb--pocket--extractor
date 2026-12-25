
from Bio.PDB import PDBParser
from src.cleaner import find_pocket_residues

parser = PDBParser(QUIET=True)

structure = parser.get_structure(
    "1CA2",
    "input/pdb1ca2.ent"
)

pocket = find_pocket_residues(
    structure,
    ligand_name="ZN",
    radius=5.0,
    chain_id="A"
)

print("Selected chain: A")
print("Pocket residues found:", len(pocket))

for residue in pocket:
    print(residue)
