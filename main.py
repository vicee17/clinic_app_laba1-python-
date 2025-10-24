from datetime import datetime

from models import Gender, Status, Address, Patient, Doctor, Appointment
from repositories import InMemoryRepository
from services import PatientService, AppointmentService
from serializers import JSONSerializer, XMLSerializer
from exceptions import PatientNotFoundException, ClinicException


if __name__ == "__main__":
    patient_repo = InMemoryRepository()
    appointment_repo = InMemoryRepository()
    patient_service = PatientService(patient_repo)
    appointment_service = AppointmentService(appointment_repo)

    addr = Address("Main St", "Moscow", "101000")
    patient = Patient("John", "Doe", datetime(1990, 1, 1), Gender.MALE, addr, "")
    patient_service.create_patient(patient)

    doctor = Doctor("Jane", "Smith", datetime(1980, 1, 1), Gender.FEMALE, addr, "D1", "Cardiology")
    appointment = Appointment("", patient, doctor, datetime(2025, 11, 1, 10, 0))
    appointment_service.create_appointment(appointment)

    json_serializer = JSONSerializer()
    xml_serializer = XMLSerializer()

    try:
        json_serializer.to_file(patient_service.list_patients(), "patients.json")
        xml_serializer.to_file(appointment_service.list_appointments(), "appointments.xml")

        loaded_patients = json_serializer.from_file("patients.json")
        print("Loaded patients:", loaded_patients)
    except ClinicException as e:
        print(f"Serialization error: {e}")

    try:
        patient_service.get_patient("P999")
    except PatientNotFoundException as e:
        print(f"Handled exception: {e}")