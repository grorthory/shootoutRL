from __future__ import annotations
from typing import List, Optional

class BodyPart:
    def __init__(self,
                 name: str,
                 hp: int,
                 coverage: float,
                 is_vital: bool = False,
                 is_internal: bool = False,
                 sub_parts: Optional[List[BodyPart]] = None
    ):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.coverage = coverage
        self.is_vital = is_vital
        self.is_internal = is_internal
        self.sub_parts = sub_parts or []
        self.parent_part: Optional[BodyPart] = None
        for sub in self.sub_parts:
            sub.parent_part = self

    @property
    def is_destroyed(self) -> bool:
        return self.hp <= 0
