import numpy as np
from pathlib import Path
def calculate_distance(atom1, atom2):
    """Calculate Euclidean distance between 2 3d coordinates"""
    coord1= np.array(atom1)
    coord2= np.array(atom2)
    distance= np.linalg.norm(coord1 - coord2)
    return distance


def calculate_distances(ligand_atom, protein_atoms):
    """
    Calculate distances between one ligand atom
    and multiple protein atoms.
    """
    ligand_coord = np.array(ligand_atom)
    protein_coords = np.array(protein_atoms)
    differences = protein_coords - ligand_coord
    distances = np.linalg.norm(differences, axis=1)
    return distances

def select_highest_occupancy_atoms(residue):
    selected_atoms = []

    for atom in residue.get_atoms():

        if atom.is_disordered() == 2:
            alternatives = list(atom.child_dict.values())

            selected_atom = max(
                alternatives,
                key=lambda a: (
                    a.get_occupancy() or 0,
                    a.get_altloc() == "A"
                )
            )

            selected_atoms.append(selected_atom)

        else:
            selected_atoms.append(atom)

    return selected_atoms

def find_pocket_residues(
    structure,
    ligand_name="ZN",
    radius=5.0,
    chain_id=None
):
    """
    Find protein residues within a specified distance
    of a target ligand.
    """

    pocket_residues = []

    # Validate inputs
    if radius <= 0:
        raise ValueError("Radius must be greater than zero.")

    ligand_name = ligand_name.strip().upper()

    available_chains = [
        chain.id
        for model in structure
        for chain in model
    ]

    if chain_id is not None and chain_id not in available_chains:
        raise ValueError(
            f"Chain '{chain_id}' not found in structure."
        )

    ligand_found = False

    for model in structure:
        for chain in model:

            if chain_id is not None and chain.id != chain_id:
                continue

            ligand_atoms = []

            # Locate target ligand
            for residue in chain:
                if residue.resname.strip().upper() == ligand_name:
                    ligand_atoms.extend(select_highest_occupancy_atoms(residue))

            if not ligand_atoms:
                continue

            ligand_found = True

            ligand_coords = [
                atom.coord for atom in ligand_atoms
            ]

            # Examine standard protein residues
            for residue in chain:

                if residue.id[0] != " ":
                    continue

                protein_atoms = select_highest_occupancy_atoms(residue)

                if not protein_atoms:
                    continue

                protein_coords = [
                    atom.coord for atom in protein_atoms
                ]

                distances = []

                for ligand_coord in ligand_coords:
                    distances.extend(
                        calculate_distances(
                            ligand_coord,
                            protein_coords
                        )
                    )

                minimum_distance = min(distances)

                if minimum_distance <= radius:
                    pocket_residues.append({
                        "model_id":model.id,
                        "chain": chain.id,
                        "residue": residue.resname,
                        "residue_number": residue.id[1],
                        "minimum_distance": round(
                            float(minimum_distance), 3
                        )
                    })

    # Validate that the ligand was actually found
    if not ligand_found:
        raise ValueError(
            f"Ligand '{ligand_name}' not found "
            f"in the selected structure or chain."
        )

    return pocket_residues

import pandas as pd


def export_pocket_csv(pocket_residues, output_path):
    """
    Export extracted pocket residues to a CSV file.
    """

    columns = [
        "model_id",
        "chain",
        "residue",
        "residue_number",
        "minimum_distance"
    ]

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df = pd.DataFrame(
        pocket_residues,
        columns=columns
    )

    df.to_csv(output_path, index=False)

    print(f"Pocket CSV saved to: {output_path}")