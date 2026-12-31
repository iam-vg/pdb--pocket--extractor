import hashlib
from database.connection import SessionLocal
from database.models import Sequence

def calculate_checksum(sequence):
    """Generate a SHA-256 checksum for a biological sequence."""

    normalised_sequence = "".join(sequence.split()).upper()

    return hashlib.sha256(
        normalised_sequence.encode("utf-8")
    ).hexdigest()

def validate_protein_sequence(sequence):
    """Validate a protein sequence using the standard amino acid alphabet."""
    valid_amino_acids = set("ACDEFGHIKLMNPQRSTVWY")

    normalised = "".join(sequence.split()).upper()

    if not normalised:
        raise ValueError("Protein sequence cannot be empty.")

    invalid = set(normalised) - valid_amino_acids

    if invalid:
        raise ValueError(f"Invalid amino acid characters: {invalid}")

    return normalised

def store_sequence(sequence_id, entity_id, sequence, sequence_type="protein"):
    """Validate, checksum and store a biological sequence."""

    # Step 1: Validate sequence
    if sequence_type == "protein":
        normalised = validate_protein_sequence(sequence)
    else:
        raise ValueError("Only protein sequences are supported currently.")

    # Step 2: Calculate checksum
    checksum = calculate_checksum(normalised)

    # Step 3: Connect to database
    db = SessionLocal()

    try:
        # Step 4: Prevent duplicate sequence IDs
        existing = db.query(Sequence).filter_by(
            sequence_id=sequence_id
        ).first()

        if existing:
            raise ValueError(
                f"Sequence ID '{sequence_id}' already exists."
            )

        # Step 5: Create database record
        record = Sequence(
            sequence_id=sequence_id,
            entity_id=entity_id,
            sequence_type=sequence_type,
            sequence_data=normalised,
            checksum=checksum
        )

        # Step 6: Save record
        db.add(record)
        db.commit()

        return checksum

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()