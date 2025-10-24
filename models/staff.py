from typing import List, Dict, Any
from datetime import datetime

from .base import Person, Address, Gender


class Doctor(Person):
    def __init__(
      self, 
      first_name: str, 
      last_name: str, 
      birth_date: datetime, 
      gender: Gender,
      address: Address, 
      doctor_id: str, 
      specialty: str) -> None:
        super().__init__(first_name, last_name, birth_date, gender, address)
        self.doctor_id: str = doctor_id
        self.specialty: str = specialty
        self.appointments: List[Appointment] = []

    def get_full_name(self) -> str:
        return f"Dr. {self.first_name} {self.last_name} ({self.specialty})"

    def to_dict(self) -> Dict[str, Any]:
        """Для сериализации."""
        base_dict = super().to_dict()
        base_dict.update({
            'doctor_id': self.doctor_id,
            'specialty': self.specialty,
            'appointments': [a.to_dict() for a in self.appointments]  # Рекурсивно
        })
        return base_dict


class Nurse(Person):
    def __init__(
      self, 
      first_name: str, 
      last_name: str, 
      birth_date: datetime, 
      gender: Gender,
      address: Address, 
      nurse_id: str) -> None:
        super().__init__(first_name, last_name, birth_date, gender, address)
        self.nurse_id: str = nurse_id

    def get_full_name(self) -> str:
        return f"Nurse {self.first_name} {self.last_name}"

    def to_dict(self) -> Dict[str, Any]:
        base_dict = super().to_dict()
        base_dict['nurse_id'] = self.nurse_id
        return base_dict


class Receptionist(Person):
    def __init__(
      self, 
      first_name: str, 
      last_name: str, 
      birth_date: datetime, 
      gender: Gender,
      address: Address, 
      receptionist_id: str) -> None:
        super().__init__(first_name, last_name, birth_date, gender, address)
        self.receptionist_id: str = receptionist_id

    def get_full_name(self) -> str:
        return f"Receptionist {self.first_name} {self.last_name}"

    def to_dict(self) -> Dict[str, Any]:
        base_dict = super().to_dict()
        base_dict['receptionist_id'] = self.receptionist_id
        return base_dict