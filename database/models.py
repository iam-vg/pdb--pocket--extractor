from datetime import datetime, timezone
from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy import Column, String, DateTime, Text
from database.connection import Base


class Entity(Base):
    __tablename__ = "entities"

    # Unique internal identity
    entity_id = Column(String(50), primary_key=True)

    # protein, gene, DNA, RNA, disease, molecule
    entity_type = Column(String(50), nullable=False)

    # Biological entity name
    name = Column(String(255), nullable=False)

    # external or user_created
    origin = Column(String(30), nullable=False)

    # Creation timestamp
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
class ExternalIdentifier(Base):
    __tablename__ = "external_identifiers"

    id = Column(String(100), primary_key=True)

    entity_id = Column(
        String(50),
        ForeignKey("entities.entity_id"),
        nullable=False
    )

    source = Column(String(50), nullable=False)
    accession = Column(String(100), nullable=False)
    url = Column(String(500))

    __table_args__ = (
        UniqueConstraint(
            "source",
            "accession",
            name="uq_source_accession"
        ),
    )

class Sequence(Base):
    __tablename__ = "sequences"

    sequence_id = Column(String(100), primary_key=True)

    entity_id = Column(
        String(50),
        ForeignKey("entities.entity_id"),
        nullable=False
    )

    sequence_type = Column(
        String(30),
        nullable=False
    )

    sequence_data = Column(
        Text,
        nullable=False
    )

    checksum = Column(
        String(64),
        nullable=False,
        index=True
    )

    version_label = Column(String(100))

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )