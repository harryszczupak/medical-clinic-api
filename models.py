from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

# 1. Model Pacjenta
class PatientModel(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)
    role = Column(String, default="patient")
    hashed_password = Column(String)
   
    appointments_as_patient = relationship("AppointmentModel", back_populates="patient")


# 2. Model Lekarza
class DoctorModel(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    first_name = Column(String, index=True)
    last_name = Column(String, index=True)
    specialization = Column(String, index=True)

  
    appointments_as_doctor = relationship("AppointmentModel", back_populates="doctor")


# 3. Model Wizyty 
class AppointmentModel(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), index=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), index=True)
    date = Column(String, index=True)
    time = Column(String, index=True)


    patient = relationship("PatientModel", back_populates="appointments_as_patient")
    

    doctor = relationship("DoctorModel", back_populates="appointments_as_doctor")