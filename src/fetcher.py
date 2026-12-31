from pathlib import Path
from Bio.PDB import PDBList


def download_pdb(pdb_id, output_dir="input"):

    pdb_id = pdb_id.strip().upper()

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    downloader = PDBList()

    file_path = downloader.retrieve_pdb_file(
        pdb_id,
        pdir=str(output_path),
        file_format="mmCif",
        overwrite=False
    )

    if file_path is None:
        raise RuntimeError(
            f"Could not download PDB structure: {pdb_id}"
        )

    downloaded_file = Path(file_path)

    if not downloaded_file.exists():
        raise FileNotFoundError(
            f"Downloaded file not found: {downloaded_file}"
        )

    return downloaded_file