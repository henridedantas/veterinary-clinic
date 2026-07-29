from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import Base, engine, SessionLocal

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Veterinary Clinic API",
    description="Backend API for managing a veterinary clinic",
    version="1.0.0"
)


# ==========================
# Database Dependency
# ==========================

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ==========================
# Root
# ==========================

@app.get("/")
def root():
    return {
        "message": "Welcome to the Veterinary Clinic API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "OK"
    }


# ==========================
# Owner Endpoints
# ==========================

@app.post("/owners", response_model=schemas.OwnerResponse)
def create_owner(
    owner: schemas.OwnerCreate,
    db: Session = Depends(get_db)
):
    return crud.create_owner(db, owner)


@app.get("/owners", response_model=list[schemas.OwnerResponse])
def get_owners(
    db: Session = Depends(get_db)
):
    return crud.get_owners(db)


@app.get("/owners/{owner_id}", response_model=schemas.OwnerResponse)
def get_owner(
    owner_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_owner(db, owner_id)


@app.delete("/owners/{owner_id}")
def delete_owner(
    owner_id: int,
    db: Session = Depends(get_db)
):
    owner = crud.delete_owner(db, owner_id)

    if owner is None:
        return {
            "message": "Owner not found."
        }

    return {
        "message": "Owner deleted successfully."
    }

# ==========================
# Pet Endpoints
# ==========================

@app.post("/pets", response_model=schemas.PetResponse)
def create_pet(
    pet: schemas.PetCreate,
    db: Session = Depends(get_db)
):
    return crud.create_pet(db, pet)


@app.get("/pets", response_model=list[schemas.PetResponse])
def get_pets(
    db: Session = Depends(get_db)
):
    return crud.get_pets(db)


# ==========================
# Veterinarian Endpoints
# ==========================

@app.post("/veterinarians", response_model=schemas.VeterinarianResponse)
def create_veterinarian(
    veterinarian: schemas.VeterinarianCreate,
    db: Session = Depends(get_db)
):
    return crud.create_veterinarian(db, veterinarian)


@app.get("/veterinarians", response_model=list[schemas.VeterinarianResponse])
def get_veterinarians(
    db: Session = Depends(get_db)
):
    return crud.get_veterinarians(db)


# ==========================
# Appointment Endpoints
# ==========================

@app.post("/appointments")
def create_appointment(
    appointment: schemas.AppointmentCreate,
    db: Session = Depends(get_db)
):
    result = crud.create_appointment(db, appointment)

    if result is None:
        return {
            "message": "This veterinarian already has an appointment at the selected date and time."
        }

    return result


@app.get("/appointments", response_model=list[schemas.AppointmentResponse])
def get_appointments(
    db: Session = Depends(get_db)
):
    return crud.get_appointments(db)