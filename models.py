from sqlalchemy import Column, Integer, String, ForeignKey, Date, Time
from sqlalchemy.orm import relationship

from database import Base


# ==========================
# Owner
# ==========================
class Owner(Base):
    __tablename__ = "owner"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    phone = Column(String(20))
    email = Column(String(100))

    pets = relationship(
        "Pet",
        back_populates="owner",
        cascade="all, delete"
    )


# ==========================
# Pet
# ==========================
class Pet(Base):
    __tablename__ = "pet"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    species = Column(String(50), nullable=False)
    breed = Column(String(100))
    age = Column(Integer)

    owner_id = Column(Integer, ForeignKey("owner.id"))

    owner = relationship(
        "Owner",
        back_populates="pets"
    )

    appointments = relationship(
        "Appointment",
        back_populates="pet",
        cascade="all, delete"
    )


# ==========================
# Veterinarian
# ==========================
class Veterinarian(Base):
    __tablename__ = "veterinarian"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    license_number = Column(String(30), unique=True, nullable=False)

    appointments = relationship(
        "Appointment",
        back_populates="veterinarian",
        cascade="all, delete"
    )


# ==========================
# Appointment
# ==========================
class Appointment(Base):
    __tablename__ = "appointment"

    id = Column(Integer, primary_key=True, index=True)

    appointment_date = Column(Date, nullable=False)
    appointment_time = Column(Time, nullable=False)

    reason = Column(String(255))

    pet_id = Column(
        Integer,
        ForeignKey("pet.id"),
        nullable=False
    )

    veterinarian_id = Column(
        Integer,
        ForeignKey("veterinarian.id"),
        nullable=False
    )

    pet = relationship(
        "Pet",
        back_populates="appointments"
    )

    veterinarian = relationship(
        "Veterinarian",
        back_populates="appointments"
    )