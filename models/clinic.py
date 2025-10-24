from __future__ import annotations
from typing import List, Dict, Any
from datetime import datetime

from .base import Status, Address
from .patients import Patient


class Department:
    def __init__(self, department_id: str, name: str) -> None:
        self.department_id: str = department_id
        self.name: str = name
        self.doctors: List['Doctor'] = [] 
        self.nurses: List['Nurse'] = []    

    def add_doctor(self, doctor: 'Doctor') -> None:  #
        self.doctors.append(doctor)

    def add_nurse(self, nurse: 'Nurse') -> None:    
        self.nurses.append(nurse)

    def to_dict(self) -> Dict[str, Any]:
        return {
            'department_id': self.department_id,
            'name': self.name,
            'doctors': [d.to_dict() for d in self.doctors],
            'nurses': [n.to_dict() for n in self.nurses]
        }


class Clinic:
    def __init__(self, clinic_id: str, name: str) -> None:
        self.clinic_id: str = clinic_id
        self.name: str = name
        self.departments: List['Department'] = []
        self.patients: List[Patient] = []
        self.appointments: List['Appointment'] = []

    def add_department(self, department: 'Department') -> None:
        self.departments.append(department)

    def add_patient(self, patient: Patient) -> None:
        self.patients.append(patient)

    def to_dict(self) -> Dict[str, Any]:
        return {
            'clinic_id': self.clinic_id,
            'name': self.name,
            'departments': [d.to_dict() for d in self.departments],
            'patients': [p.to_dict() for p in self.patients],
            'appointments': [a.to_dict() for a in self.appointments]
        }


class Appointment:
    def __init__(self, appointment_id: str, patient: Patient, doctor: 'Doctor', date_time: datetime,  # Строка для Doctor
                 status: Status = Status.SCHEDULED) -> None:
        self.appointment_id: str = appointment_id
        self.patient: Patient = patient
        self.doctor: 'Doctor' = doctor  
        self.date_time: datetime = date_time
        self.status: Status = status

    def update_status(self, new_status: Status) -> None:
        self.status = new_status

    def to_dict(self) -> Dict[str, Any]:
        return {
            'appointment_id': self.appointment_id,
            'patient_id': self.patient.patient_id,
            'doctor_id': self.doctor.doctor_id,
            'date_time': self.date_time.isoformat(),
            'status': self.status.value
        }


class Medicine:
    def __init__(self, medicine_id: str, name: str, manufacturer: str) -> None:
        self.medicine_id: str = medicine_id
        self.name: str = name
        self.manufacturer: str = manufacturer

        return {
            'medicine_id': self.medicine_id,
            'name': self.name,
            'manufacturer': self.manufacturer
        }