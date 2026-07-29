# Veterinary Clinic API

A RESTful backend API for managing a veterinary clinic, developed with FastAPI and SQLAlchemy.

## Features

- Owner management
- Pet management
- Veterinarian management
- Appointment scheduling
- Prevents duplicate appointments for the same veterinarian at the same date and time

## Technologies

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn
- Pydantic

## Project Structure

```
app/
├── crud.py
├── database.py
├── main.py
├── models.py
└── schemas.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/henridedantas/veterinary-clinic.git
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the server, access:

```
http://127.0.0.1:8000/docs
```

## Available Endpoints

### Owners

- POST /owners
- GET /owners
- GET /owners/{id}
- DELETE /owners/{id}

### Pets

- POST /pets
- GET /pets

### Veterinarians

- POST /veterinarians
- GET /veterinarians

### Appointments

- POST /appointments
- GET /appointments

## License

This project is intended for educational and portfolio purposes.
