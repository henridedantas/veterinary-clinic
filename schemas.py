from datetime import date, time

from pydantic import BaseModel, EmailStr


# ==========================
# Owner
# ==========================

class OwnerCreate(BaseModel):
    full_name: str
    phone: str
    email: EmailStr


class OwnerResponse(OwnerCreate):
    id: int

    class Config:
        from_attributes = True


# ==========================
# Pet
# ==========================

class PetCreate(BaseModel):
    name: str
    species: str
    breed: str
    age: int
    owner_id: int


class PetResponse(PetCreate):
    id: int

    class Config:
        from_attributes = True


# ==========================
# Veterinarian
# ==========================

class VeterinarianCreate(BaseModel):
    full_name: str
    license_number: str


class VeterinarianResponse(VeterinarianCreate):
    id: int

    class Config:
        from_attributes = True


# ==========================
# Appointment
# ==========================

class AppointmentCreate(BaseModel):
    appointment_date: date
    appointment_time: time
    reason: str
    pet_id: int
    veterinarian_id: int


class AppointmentResponse(AppointmentCreate):
    id: int

    class Config:
        from_attributes = True