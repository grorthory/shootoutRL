from __future__ import annotations

from typing import TYPE_CHECKING, List
import random
from bodypart import BodyPart
from components.base_component import BaseComponent
from render_order import RenderOrder
import color

if TYPE_CHECKING:
    from entity import Actor


class Fighter(BaseComponent):
    parent: Actor

    def __init__(self, root_parts: List[BodyPart]):
        self.root_parts = root_parts

    def check_death(self) -> bool:
        return any(self._is_vital_destroyed(self.root_parts))

    def _is_vital_destroyed(self, root_parts) -> List[bool]:
        results = []
        for p in root_parts:
            if p.is_vital and p.is_destroyed:
                results.append(True)
            results.extend(self._is_vital_destroyed(p.sub_parts))
        return results

    def take_damage(self, amount: int):
        target = random.choice(self.root_parts)

        self.apply_damage_to_part(target, amount)

    def apply_damage_to_part(self, part: BodyPart, amount: int):
        if amount <= 0: return

        # Log the hit
        self.engine.message_log.add_message(f"The {part.name} is hit for {amount} damage!")

        # Apply damage to the current part
        part.hp -= amount

        for sub in part.sub_parts:
            if not sub.is_destroyed and random.random() < 0.4:  # 40% chance to bleed through
                seep_damage = amount // 2  # Sub-parts take half damage
                self.apply_damage_to_part(sub, seep_damage)

    def die(self) -> None:
        if self.engine.player is self.parent:
            death_message = "You died!"
            death_message_color = color.player_die
        else:
            death_message = f"{self.parent.name} is dead!"
            death_message_color = color.enemy_die

        self.parent.char = "%"
        self.parent.color = (191, 0, 0)
        self.parent.blocks_movement = False
        self.parent.ai = None
        self.parent.name = f"remains of {self.parent.name}"
        self.parent.render_order = RenderOrder.CORPSE

        self.engine.message_log.add_message(death_message, death_message_color)

        self.engine.player.level.add_xp(self.parent.level.xp_given)
