from sqlalchemy.orm import Session

import models
import schemas


# ==========================
# OWNER
# ==========================

def create_owner(db: Session, owner: schemas.OwnerCreate):
    db_owner = models.Owner(**owner.model_dump())

    db.add(db_owner)
    db.commit()
    db.refresh(db_owner)

    return db_owner


def get_owners(db: Session):
    return db.query(models.Owner).all()


def get_owner(db: Session, owner_id: int):
    return db.query(models.Owner).filter(models.Owner.id == owner_id).first()


def delete_owner(db: Session, owner_id: int):
    owner = get_owner(db, owner_id)

    if owner:
        db.delete(owner)
        db.commit()

    return owner


# ==========================
# PET
# ==========================

def create_pet(db: Session, pet: schemas.PetCreate):
    db_pet = models.Pet(**pet.model_dump())

    db.add(db_pet)
    db.commit()
    db.refresh(db_pet)

    return db_pet


def get_pets(db: Session):
    return db.query(models.Pet).all()


# ==========================
# VETERINARIAN
# ==========================

def create_veterinarian(db: Session, veterinarian: schemas.VeterinarianCreate):
    db_vet = models.Veterinarian(**veterinarian.model_dump())

    db.add(db_vet)
    db.commit()
    db.refresh(db_vet)

    return db_vet


def get_veterinarians(db: Session):
    return db.query(models.Veterinarian).all()


# ==========================
# APPOINTMENT
# ==========================

def create_appointment(db: Session, appointment: schemas.AppointmentCreate):

    existing = db.query(models.Appointment).filter(
        models.Appointment.veterinarian_id == appointment.veterinarian_id,
        models.Appointment.appointment_date == appointment.appointment_date,
        models.Appointment.appointment_time == appointment.appointment_time
    ).first()

    if existing:
        return None

    db_appointment = models.Appointment(**appointment.model_dump())

    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)

    return db_appointment


def get_appointments(db: Session):
    return db.query(models.Appointment).all()