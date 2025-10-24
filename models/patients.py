from typing import List, Dict, Any
from datetime import datetime
from .base import Person, Address, Gender


class Patient(Person):
    def __init__(
      self, 
      first_name: str, 
      last_name: str, 
      birth_date: datetime, 
      gender: Gender,
      address: Address,
      patient_id: str) -> None:
        super().__init__(first_name, last_name, birth_date, gender, address)
        self.patient_id: str = patient_id
        self.medical_records: List['MedicalRecord'] = []

    def get_full_name(self) -> str:
        return f"{self.first_name} {self.last_name} (Patient ID: {self.patient_id})"

    def add_medical_record(self, record: 'MedicalRecord') -> None:
        self.medical_records.append(record)

    def to_dict(self) -> Dict[str, Any]:
        base_dict = super().to_dict()
        base_dict.update({
            'patient_id': self.patient_id,
            'medical_records': [r.to_dict() for r in self.medical_records] 
        })
        return base_dict


class MedicalRecord:
    def __init__(self, record_id: str, patient: Patient, date: datetime) -> None:
        self.record_id: str = record_id
        self.patient: Patient = patient
        self.date: datetime = date
        self.diagnoses: List['Diagnosis'] = []
        self.treatments: List['Treatment'] = []
        self.prescriptions: List['Prescription'] = []

    def add_diagnosis(self, diagnosis: 'Diagnosis') -> None:
        self.diagnoses.append(diagnosis)

    def to_dict(self) -> Dict[str, Any]:
        return {
            'record_id': self.record_id,
            'patient_id': self.patient.patient_id,
            'date': self.date.isoformat(),
            'diagnoses': [d.to_dict() for d in self.diagnoses],
            'treatments': [t.to_dict() for t in self.treatments],
            'prescriptions': [p.to_dict() for p in self.prescriptions]
        }


class Diagnosis:
    def __init__(self, diagnosis_id: str, name: str, description: str) -> None:
        self.diagnosis_id: str = diagnosis_id
        self.name: str = name
        self.description: str = description

    def to_dict(self) -> Dict[str, str]:
        return {
            'diagnosis_id': self.diagnosis_id,
            'name': self.name,
            'description': self.description
        }


class Treatment:
    def __init__(self, treatment_id: str, name: str, description: str) -> None:
        self.treatment_id: str = treatment_id
        self.name: str = name
        self.description: str = description

    def to_dict(self) -> Dict[str, str]:
        return {
            'treatment_id': self.treatment_id,
            'name': self.name,
            'description': self.description
        }


class Prescription:
    def __init__(
      self,
      prescription_id: str, 
      medicine: 'Medicine', 
      dosage: str, 
      duration: str) -> None:
        self.prescription_id: str = prescription_id
        self.medicine: 'Medicine' = medicine
        self.dosage: str = dosage
        self.duration: str = duration

    def to_dict(self) -> Dict[str, Any]:
        return {
            'prescription_id': self.prescription_id,
            'medicine': self.medicine.to_dict(),
            'dosage': self.dosage,
            'duration': self.duration
        }