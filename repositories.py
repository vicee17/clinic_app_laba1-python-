from abc import ABC, abstractmethod
from typing import List, Optional, Any, Dict

from models import Patient, Doctor, Appointment


class Repository(ABC):
    @abstractmethod
    def create(self, entity: Any) -> None:
        pass

    @abstractmethod
    def read(self, entity_id: str) -> Optional[Any]:
        pass

    @abstractmethod
    def update(self, entity: Any) -> None:
        pass

    @abstractmethod
    def delete(self, entity_id: str) -> None:
        pass

    @abstractmethod
    def list_all(self) -> List[Any]:
        pass


class InMemoryRepository(Repository):
    def __init__(self) -> None:
        self._storage: Dict[str, Any] = {}

    def create(self, entity: Any) -> None:
        if hasattr(entity, 'patient_id'):
            entity_id = entity.patient_id
        elif hasattr(entity, 'doctor_id'):
            entity_id = entity.doctor_id
        elif hasattr(entity, 'appointment_id'):
            entity_id = entity.appointment_id
        else:
            raise ValueError("Entity must have an ID attribute")
        self._storage[entity_id] = entity
        print(f"Entity {entity_id} created in memory.")

    def read(self, entity_id: str) -> Optional[Any]:
        return self._storage.get(entity_id)

    def update(self, entity: Any) -> None:
        if hasattr(entity, 'patient_id'):
            entity_id = entity.patient_id
        elif hasattr(entity, 'doctor_id'):
            entity_id = entity.doctor_id
        elif hasattr(entity, 'appointment_id'):
            entity_id = entity.appointment_id
        else:
            raise ValueError("Entity must have an ID attribute")
        self._storage[entity_id] = entity
        print(f"Entity {entity_id} updated in memory.")

    def delete(self, entity_id: str) -> None:
        self._storage.pop(entity_id, None)
        print(f"Entity {entity_id} deleted from memory.")

    def list_all(self) -> List[Any]:
        return list(self._storage.values())