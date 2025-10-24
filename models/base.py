from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum
from typing import List, Dict, Any


class Gender(Enum):
    MALE = "male"
    FEMALE = "female"


class Status(Enum):
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Address:
    def __init__(self, street: str, city: str, postal_code: str) -> None:
        self.street: str = street
        self.city: str = city
        self.postal_code: str = postal_code

    def to_dict(self) -> Dict[str, str]:
        return {
            'street': self.street,
            'city': self.city,
            'postal_code': self.postal_code
        }


class Person(ABC):
    def __init__(
      self, 
      first_name: str, 
      last_name: str, 
      birth_date: datetime, 
      gender: Gender, 
      address: Address) -> None:
        self.first_name: str = first_name
        self.last_name: str = last_name
        self.birth_date: datetime = birth_date
        self.gender: Gender = gender
        self.address: Address = address

    @abstractmethod
    def get_full_name(self) -> str:
        pass

    def __str__(self) -> str:
        return f"{self.get_full_name()}, {self.gender.value}, {self.address.city}"

    def to_dict(self) -> Dict[str, Any]:
        return {
            'first_name': self.first_name,
            'last_name': self.last_name,
            'birth_date': self.birth_date.isoformat(),
            'gender': self.gender.value,
            'address': self.address.to_dict()
        }