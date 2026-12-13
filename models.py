from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
import uuid

class Status(Enum):
    PENDING = 'pending'
    IN_PROGRESS = 'in_progress'
    COMPLETED = 'completed'

@dataclass
class Task:
    name: str
    id: str = field(default_factory = lambda: str(uuid.uuid4()))
    status: Status = Status.PENDING

    def to_dict(self) -> dict:
        return {
            'name': self.name,
            'id': self.id,
            'status' : self.status.value
        }

    @classmethod
    def from_dict(cls, task_as_dict) -> Task:
        return cls(task_as_dict['name'], task_as_dict['id'], Status(task_as_dict['status']))