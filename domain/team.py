from dataclasses import dataclass


@dataclass
class Team:
    id: int
    name: str
    format: str

    def __str__(self):
        return f"[{self.id}] {self.name} ({self.format})"
