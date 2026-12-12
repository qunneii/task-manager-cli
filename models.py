from dataclasses import dataclass, field
from enum import Enum
import uuid

class Status(Enum):
    PENDING = 'pending'
    IN_PROGRESS = 'in_progress'
    COMPLETED = 'completed'

@dataclass
class Task:
    id: str = field(default_factory = lambda: str(uuid.uuid4()), init=False)
    name: str
    status: Status = 'pending'
