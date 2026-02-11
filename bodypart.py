from __future__ import annotations
from typing import List, Optional

class BodyPart:
    def __init__(self, name: str, hp: int, is_vital: bool = False, sub_parts: Optional[List[BodyPart]] = None):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.is_vital = is_vital
        self.sub_parts = sub_parts or []

    @property
    def is_destroyed(self) -> bool:
        return self.hp <= 0
