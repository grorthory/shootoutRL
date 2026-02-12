from __future__ import annotations

from typing import TYPE_CHECKING

from components.base_component import BaseComponent
from equipment_types import EquipmentType

if TYPE_CHECKING:
    from entity import Item


class Equippable(BaseComponent):
    parent: Item

    def __init__(
        self,
        equipment_type: EquipmentType
    ):
        self.equipment_type = equipment_type

class Weapon(Equippable):
    def __init__(self, damage: int, reach: float):
        super().__init__(equipment_type=EquipmentType.WEAPON)
        self.damage = damage
        self.reach = reach

class Apparel(Equippable):
    def __init__(self):
        super().__init__(equipment_type=EquipmentType.ARMOR)
