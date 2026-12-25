import argparse
from pathlib import Path

from Bio.PDB import PDBParser

from src.cleaner import (
    find_pocket_residues,
    export_pocket_csv,
    export_cleaned_pdb,
    create_extraction_summary
)

def positive_float(value):

    try:
        number = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError(
            "Radius must be a number."
        )

    if number <= 0:
        raise argparse.ArgumentTypeError(
            "Radius must be greater than zero."
        )

    return number
def parse_arguments():

    parser = argparse.ArgumentParser(
        description="Extract ligand-binding pockets from PDB structures."
    )

    parser.add_argument(
        "input",
        help="Path to the input PDB file"
    )

    parser.add_argument(
        "--ligand",
        default="ZN",
        help="Target ligand residue name (default: ZN)"
    )

    parser.add_argument(
        "--radius",
        type=positive_float,
        default=5.0,
        help="Pocket search radius in Angstrom (default: 5.0)"
    )

    return parser.parse_args()

def main():

    args = parse_arguments()

    input_file = Path(args.input)

    if not input_file.exists():
        raise SystemExit(
            f"Error: Input PDB file not found: {input_file}"
    )

    if args.radius <= 0:
        raise SystemExit("Error:Radius must be greater than zero.")

    parser = PDBParser(QUIET=True)

    structure = parser.get_structure(
        input_file.stem,
        str(input_file)
    )

    pocket = find_pocket_residues(
        structure,
        ligand_name=args.ligand,
        radius=args.radius
    )

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    export_pocket_csv(
        pocket,
        output_dir / "pocket.csv"
    )

    export_cleaned_pdb(
        structure,
        output_dir / "cleaned.pdb",
        args.ligand
    )

    create_extraction_summary(
        input_file,
        args.ligand,
        args.radius,
        pocket,
        output_dir / "summary.txt"
    )

    print("\nExtraction completed successfully.")
    print(f"Pocket residues found: {len(pocket)}")
if __name__ == "__main__":
    main()