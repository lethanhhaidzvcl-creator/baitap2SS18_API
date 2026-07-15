from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey,
    UniqueConstraint
)
from sqlalchemy.orm import relationship

from database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    student_code = Column(
        String(50),
        unique=True,
        nullable=False
    )

    full_name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(100),
        unique=True,
        nullable=False
    )

    status = Column(
        String(20),
        default="ACTIVE",
        nullable=False
    )

    registrations = relationship(
        "Registration",
        back_populates="student"
    )


class Workshop(Base):
    __tablename__ = "workshops"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    title = Column(
        String(150),
        nullable=False
    )

    description = Column(
        Text
    )

    maximum_participants = Column(
        Integer,
        nullable=False
    )

    status = Column(
        String(20),
        default="OPEN",
        nullable=False
    )

    start_time = Column(
        DateTime,
        nullable=False
    )

    registrations = relationship(
        "Registration",
        back_populates="workshop"
    )


class Registration(Base):
    __tablename__ = "registrations"

    __table_args__ = (
        UniqueConstraint(
            "student_id",
            "workshop_id",
            name="uq_student_workshop"
        ),
    )

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )

    workshop_id = Column(
        Integer,
        ForeignKey("workshops.id"),
        nullable=False
    )

    registered_at = Column(
        DateTime,
        default=datetime.now,
        nullable=False
    )

    status = Column(
        String(20),
        default="ACTIVE",
        nullable=False
    )

    student = relationship(
        "Student",
        back_populates="registrations"
    )

    workshop = relationship(
        "Workshop",
        back_populates="registrations"
    )