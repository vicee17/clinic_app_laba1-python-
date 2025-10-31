from datetime import datetime
from typing import List

from models import Gender, Status, Address, Patient, Doctor, Appointment
from repositories import InMemoryRepository
from services import PatientService, AppointmentService
from serializers import JSONSerializer, XMLSerializer
from exceptions import PatientNotFoundException, AppointmentNotFoundException, InvalidDateException, ClinicException


def parse_date(date_str: str) -> datetime:
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        print("Ошибка: Дата в формате YYYY-MM-DD (e.g., 1990-01-01)")
        return None


def parse_datetime(datetime_str: str) -> datetime:
    try:
        return datetime.strptime(datetime_str, "%Y-%m-%d %H:%M")
    except ValueError:
        print("Ошибка: Дата/время в формате YYYY-MM-DD HH:MM (e.g., 2025-11-01 10:00)")
        return None


def parse_gender(gender_str: str) -> Gender:
    gender_str = gender_str.lower()
    if gender_str == "male":
        return Gender.MALE
    elif gender_str == "female":
        return Gender.FEMALE
    else:
        print("Ошибка: Пол 'male' или 'female'")
        return None


def parse_status(status_str: str) -> Status:
    status_str = status_str.lower()
    if status_str == "scheduled":
        return Status.SCHEDULED
    elif status_str == "completed":
        return Status.COMPLETED
    elif status_str == "cancelled":
        return Status.CANCELLED
    else:
        print("Ошибка: Статус 'scheduled', 'completed' или 'cancelled'")
        return None


def serialize_data(patient_service: PatientService, appointment_service: AppointmentService):
    json_serializer = JSONSerializer()
    xml_serializer = XMLSerializer()
    try:
        json_serializer.to_file(patient_service.list_patients(), "patients.json")
        xml_serializer.to_file(appointment_service.list_appointments(), "appointments.xml")
        print("Данные сохранены в patients.json и appointments.xml")
    except ClinicException as e:
        print(f"Ошибка сериализации: {e}")


def cli_mode(patient_service: PatientService, appointment_service: AppointmentService):
    print("Команды:")
    print("  add_patient — добавить пациента")
    print("  list_patients — список пациентов")
    print("  get_patient <id> — получить пациента по ID")
    print("  update_patient <id> — обновить пациента по ID (новое имя)")
    print("  delete_patient <id> — удалить пациента по ID")
    print("  add_appointment — добавить запись")
    print("  list_appointments — список записей")
    print("  get_appointment <id> — получить запись по ID")
    print("  update_status <id> <status> — обновить статус записи (scheduled/completed/cancelled)")
    print("  delete_appointment <id> — удалить запись по ID")
    print("  serialize — сериализовать в JSON/XML")
    print("  help — помощь")
    print("  exit — выход")

    addr_template = Address("Main St", "Moscow", "101000") 
    doctor_template = Doctor("Jane", "Smith", datetime(1980, 1, 1), Gender.FEMALE, addr_template, "D1", "Cardiology") 

    while True:
        command = input("\n> ").strip().split()
        if not command:
            continue

        cmd = command[0].lower()

        if cmd == "exit":
            print("Выход.")
            break

        elif cmd == "help":
            print("Доступные команды: add_patient, list_patients, get_patient <id>, update_patient <id>, delete_patient <id>, add_appointment, list_appointments, get_appointment <id>, update_status <id> <status>, delete_appointment <id>, serialize, help, exit")

        elif cmd == "add_patient":
            first_name = input("  Имя: ").strip()
            last_name = input("  Фамилия: ").strip()
            birth_date_str = input("  Дата рождения (YYYY-MM-DD): ").strip()
            birth_date = parse_date(birth_date_str)
            if not birth_date:
                continue
            gender_str = input("  Пол (male/female): ").strip()
            gender = parse_gender(gender_str)
            if not gender:
                continue

            patient = Patient(first_name, last_name, birth_date, gender, addr_template, "")
            try:
                created = patient_service.create_patient(patient)
                print(f"Пациент добавлен: {created.get_full_name()} (ID: {created.patient_id})")
                serialize_data(patient_service, appointment_service)
            except Exception as e:
                print(f"Ошибка: {e}")

        elif cmd == "list_patients":
            patients = patient_service.list_patients()
            if not patients:
                print("Список пуст.")
            else:
                print(f"Пациенты ({len(patients)}):")
                for p in patients:
                    print(f"  - {p.get_full_name()} (ID: {p.patient_id})")

        elif cmd == "get_patient" and len(command) > 1:
            patient_id = command[1]
            try:
                got = patient_service.get_patient(patient_id)
                print(f"Пациент {patient_id}: {got.get_full_name()}")
            except PatientNotFoundException as e:
                print(f"{e}")

        elif cmd == "update_patient" and len(command) > 1:
            patient_id = command[1]
            try:
                patient = patient_service.get_patient(patient_id)
                new_name = input(f"  Новое имя для {patient.get_full_name()}: ").strip()
                if new_name:
                    patient.first_name = new_name
                updated = patient_service.update_patient(patient)
                print(f"Обновлено: {updated.get_full_name()}")
                serialize_data(patient_service, appointment_service)
            except PatientNotFoundException as e:
                print(f"{e}")

        elif cmd == "delete_patient" and len(command) > 1:
            patient_id = command[1]
            confirm = input(f"Удалить {patient_id}? (y/n): ").strip().lower()
            if confirm == "y":
                try:
                    patient_service.delete_patient(patient_id)
                    print(f"Пациент {patient_id} удалён.")
                    serialize_data(patient_service, appointment_service)
                except Exception as e:
                    print(f"Ошибка удаления: {e}")

        elif cmd == "add_appointment":
            patient_id = input("  ID пациента: ").strip()
            try:
                patient = patient_service.get_patient(patient_id)
            except PatientNotFoundException:
                print("Пациент не найден.")
                continue

            datetime_str = input("  Дата/время (YYYY-MM-DD HH:MM): ").strip()
            dt = parse_datetime(datetime_str)
            if not dt:
                continue

            appointment = Appointment("", patient, doctor_template, dt)
            try:
                created = appointment_service.create_appointment(appointment)
                print(f"Запись добавлена: ID {created.appointment_id} на {created.date_time}")
                serialize_data(patient_service, appointment_service)
            except InvalidDateException as e:
                print(f"{e}")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif cmd == "list_appointments":
            appointments = appointment_service.list_appointments()
            if not appointments:
                print("Список пуст.")
            else:
                print(f"Записи ({len(appointments)}):")
                for a in appointments:
                    print(f"  - {a.appointment_id}: {a.patient.get_full_name()} у {a.doctor.get_full_name()} ({a.date_time}, {a.status.value})")

        elif cmd == "get_appointment" and len(command) > 1:
            appointment_id = command[1]
            try:
                got = appointment_service.get_appointment(appointment_id)
                print(f"Запись {appointment_id}: {got.patient.get_full_name()} на {got.date_time} ({got.status.value})")
            except AppointmentNotFoundException as e:
                print(f"{e}")

        elif cmd == "update_status" and len(command) > 2:
            appointment_id = command[1]
            status_str = command[2]
            status = parse_status(status_str)
            if not status:
                continue
            try:
                appointment_service.update_appointment_status(appointment_id, status)
                print(f"Статус записи {appointment_id} обновлён на {status.value}")
                serialize_data(patient_service, appointment_service)
            except AppointmentNotFoundException as e:
                print(f"{e}")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif cmd == "delete_appointment" and len(command) > 1:
            appointment_id = command[1]
            confirm = input(f"Удалить {appointment_id}? (y/n): ").strip().lower()
            if confirm == "y":
                try:
                    appointment_service.delete_appointment(appointment_id)
                    print(f"Запись {appointment_id} удалена.")
                    serialize_data(patient_service, appointment_service)
                except Exception as e:
                    print(f"Ошибка удаления: {e}")

        elif cmd == "serialize":
            serialize_data(patient_service, appointment_service)

        else:
            print("Неизвестная команда. Введите 'help' для списка.")


if __name__ == "__main__":
    patient_repo = InMemoryRepository()
    appointment_repo = InMemoryRepository()
    patient_service = PatientService(patient_repo)
    appointment_service = AppointmentService(appointment_repo)

    print("=== Запуск приложения ===")
    addr = Address("Main St", "Moscow", "101000")
    demo_patients = [
        Patient("John", "Doe", datetime(1990, 1, 1), Gender.MALE, addr, ""),
        Patient("Alice", "Smith", datetime(1985, 6, 15), Gender.FEMALE, addr, ""),
        Patient("Bob", "Johnson", datetime(2000, 12, 20), Gender.MALE, addr, "")
    ]
    for p in demo_patients:
        patient_service.create_patient(p)
    print(f"Созданы {len(patient_service.list_patients())} пациентов.")

    cli_mode(patient_service, appointment_service)

    print("\nПриложение завершено!")