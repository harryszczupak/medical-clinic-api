from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
import models
from database import engine, get_db
import bcrypt


models.Base.metadata.create_all(bind=engine)

app = FastAPI()




def get_password_hash(password: str) -> str:
  
    pwd_bytes = password.encode('utf-8')
  
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
   
    return hashed_password.decode('utf-8')


# --- SCHEMATY PYDANTIC ---

class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    date: str  
    time: str 

class DoctorCreate(BaseModel):
    email: str
    first_name: str
    last_name: str  

class PatientCreate(BaseModel):
    email: str
    first_name: str
    last_name: str
    password: str 




@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post('/appointments/')
def create_appointment(appointment: AppointmentCreate, db: Session = Depends(get_db)):
    db_appointment = models.AppointmentModel(**appointment.model_dump())
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

@app.post('/doctors/')
def create_doctor(doctor: DoctorCreate, db: Session = Depends(get_db)):
    db_doctor = models.DoctorModel(**doctor.model_dump())
    db.add(db_doctor)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor

@app.post('/auth/signup',status_code=201)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
  
    secure_hash = get_password_hash(patient.password)
    print(f"DEBUG: To hasło trafia do bcrypta: {patient.password}") 
  
    db_patient = models.PatientModel(
        email=patient.email,
        first_name=patient.first_name,
        last_name=patient.last_name,
        hashed_password=secure_hash, 
        role="patient"
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient