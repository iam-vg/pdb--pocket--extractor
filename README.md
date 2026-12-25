# PDB Pocket Extractor
A Python-based bioinformatics tool for identifying ligand-binding pockets in protein structures using structural data from PDB files.

## Overview
PDB Pocket Extractor analyses protein structures and identifies amino acid residues located within a user-defined distance of a selected ligand.

It uses Biopython for parsing protein structures and NumPy for distance calculations. Extracted pocket information can be exported as CSV data, while a cleaned PDB structure and a text summary are generated for further analysis.

The project demonstrates the application of Python programming and structural bioinformatics in protein–ligand interaction analysis.

## Features

- Parse protein structures in PDB format.
- Identify selected ligands, including metal ions such as zinc.
- Extract nearby amino acid residues using a configurable distance threshold.
- Calculate minimum distances between ligand atoms and protein residues.
- Support multiple ligands and protein models.
- Handle alternate atom locations using occupancy-based selection.
- Prevent duplicate residue entries.
- Export pocket information as CSV.
- Generate cleaned PDB structures.
- Create readable TXT extraction summaries.
- Provide a command-line interface (CLI).
- Include automated tests using pytest.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/iam-vg/pdb--pocket--extractor.git
cd pdb--pocket--extractor
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux / macOS**
```bash
source .venv/bin/activate
```

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```
## Usage

Run the tool from the project root using:

```bash
python -m src.cli input/pdb1ca2.ent --ligand ZN --radius 5
```

### Command-line arguments

| Argument | Description | Default |
|---|---|---|
| `input` | Input PDB file path | Required |
| `--ligand` | Target ligand residue name | ZN |
| `--radius` | Pocket search radius in Ångströms | 5.0 |

### Example: View available options

```bash
python -m src.cli --help
```

### Generated outputs

The tool generates three files inside the `output/` directory:

- `pocket.csv` — extracted pocket residues and their minimum distances.
- `cleaned.pdb` — protein structure retaining standard protein residues and the selected ligand.
- `summary.txt` — readable extraction report.

## Testing

The project includes automated tests using `pytest`.

Run the complete test suite:

```bash
python -m pytest -v
```

The tests cover:

- Distance calculations.
- Pocket residue identification.
- Multiple ligand handling.
- Multiple protein models.
- Alternate atom locations.
- Duplicate prevention.
- CSV export.
- Cleaned PDB export.
- Extraction summary generation.
- Integrated export workflow.

**Current test status:** 9 tests passing.

## Technologies Used

- Python
- Biopython
- NumPy
- Pandas
- Pytest

## Project Status

The core extraction engine, export system, and command-line interface are implemented and tested.

## Future Improvements

- Interactive Streamlit interface.
- Three-dimensional protein visualization.
- Support for additional structural formats.
- Enhanced ligand and chain selection.
- Comparative protein–ligand pocket analysis.

## Author

GitHub: [iam-vg](https://github.com/iam-vg)