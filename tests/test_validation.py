from src.cleaner import export_pocket_csv
import pandas as pd


def test_csv_export(tmp_path):
    pocket = [
        {
            "model_id": 0,
            "chain": "A",
            "residue": "HIS",
            "residue_number": 94,
            "minimum_distance": 1.995
        },
        {
            "model_id": 0,
            "chain": "A",
            "residue": "HIS",
            "residue_number": 96,
            "minimum_distance": 2.103
        }
    ]

    output_file = tmp_path / "pocket.csv"

    export_pocket_csv(pocket, output_file)

    df = pd.read_csv(output_file)

    assert len(df) == 2
    assert list(df.columns) == [
        "model_id",
        "chain",
        "residue",
        "residue_number",
        "minimum_distance"
    ]
    assert df.iloc[0]["residue"] == "HIS"
    assert df.iloc[0]["minimum_distance"] == 1.995

def test_csv_creates_directory(tmp_path):
    pocket = [
        {
            "model_id": 0,
            "chain": "A",
            "residue": "HIS",
            "residue_number": 94,
            "minimum_distance": 1.995
        }
    ]

    output_file = tmp_path / "new_folder" / "nested" / "pocket.csv"

    export_pocket_csv(pocket, output_file)

    assert output_file.exists()
    assert output_file.parent.is_dir()