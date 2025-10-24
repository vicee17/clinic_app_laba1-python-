from datetime import datetime
from typing import List

from models import Patient, Appointment, Status
from exceptions import ClinicException, PatientNotFoundException, AppointmentNotFoundException, InvalidDateException
from repositories import Repository


class PatientService:
    def __init__(self, repository: Repository) -> None:
        self._repository: Repository = repository

    def create_patient(self, patient: Patient) -> Patient:
        try:
            patient.patient_id = f"P{len(self._repository.list_all()) + 1}"
            self._repository.create(patient)
            return patient
        except Exception as e:
            print(f"Error creating patient: {e}")
            raise ClinicException(f"Failed to create patient: {str(e)}")

    def get_patient(self, patient_id: str) -> Patient:
        patient = self._repository.read(patient_id)
        if not patient:
            raise PatientNotFoundException(f"Patient {patient_id} not found.")
        return patient

    def update_patient(self, patient: Patient) -> Patient:
        try:
            self._repository.update(patient)
            return patient
        except Exception as e:
            print(f"Error updating patient: {e}")
            raise ClinicException(f"Failed to update patient: {str(e)}")

    def delete_patient(self, patient_id: str) -> None:
        try:
            self._repository.delete(patient_id)
        except Exception as e:
            print(f"Error deleting patient: {e}")
            raise ClinicException(f"Failed to delete patient: {str(e)}")

    def list_patients(self) -> List[Patient]:
        return [p for p in self._repository.list_all() if isinstance(p, Patient)]


class AppointmentService:
    def __init__(self, repository: Repository) -> None:
        self._repository: Repository = repository

    def create_appointment(self, appointment: Appointment) -> Appointment:
        try:
            if appointment.date_time <= datetime.now():
                raise InvalidDateException("Appointment date must be in the future.")
            appointment.appointment_id = f"A{len(self._repository.list_all()) + 1}"
            self._repository.create(appointment)
            return appointment
        except InvalidDateException:
            raise
        except Exception as e:
            print(f"Error creating appointment: {e}")
            raise ClinicException(f"Failed to create appointment: {str(e)}")

    def get_appointment(self, appointment_id: str) -> Appointment:
        appointment = self._repository.read(appointment_id)
        if not appointment:
            raise AppointmentNotFoundException(f"Appointment {appointment_id} not found.")
        return appointment

    def update_appointment_status(self, appointment_id: str, status: Status) -> None:
        try:
            appointment = self.get_appointment(appointment_id)
            appointment.update_status(status)
            self._repository.update(appointment)
        except Exception as e:
            print(f"Error updating appointment: {e}")
            raise ClinicException(f"Failed to update appointment: {str(e)}")

    def delete_appointment(self, appointment_id: str) -> None:
        try:
            self._repository.delete(appointment_id)
        except Exception as e:
            print(f"Error deleting appointment: {e}")
            raise ClinicException(f"Failed to delete appointment: {str(e)}")

    def list_appointments(self) -> List[Appointment]:
        return [a for a in self._repository.list_all() if isinstance(a, Appointment)]