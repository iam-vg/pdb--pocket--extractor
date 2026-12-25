
from Bio.PDB import PDBParser

parser = PDBParser(QUIET=True)

structure = parser.get_structure(
    "1CA2",
    "input/pdb1ca2.ent"
)

for model in structure:
    for chain in model:
        for residue in chain:
            if residue.resname == "ZN":
                for atom in residue:
                    print("Chain:", chain.id)
                    print("Residue:", residue.id)
                    print("Atom:", atom.name)
                    print("Coordinates:", atom.coord)
