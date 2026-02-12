from __future__ import annotations

from typing import TYPE_CHECKING, Dict, List
import random
from bodypart import BodyPart
from components.base_component import BaseComponent
from render_order import RenderOrder
import color

if TYPE_CHECKING:
    from entity import Actor


class Fighter(BaseComponent):
    parent: Actor

    def __init__(self, root_parts: List[BodyPart], base_damage: int = 5, base_reach: float = 1.5):
        self.root_parts = root_parts
        self.base_damage = base_damage
        self.base_reach = base_reach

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
        if amount <= 0: return

        target = self.resolve_hit_location(self.root_parts[0])

        impact_chain = []
        current = target
        impact_chain.append(current)

        while current.is_internal and current.parent_part:
            current = current.parent_part
            impact_chain.append(current)

        impact_chain.reverse()

        for i in range(len(impact_chain)):
            part_to_damage = impact_chain[i]


            if i == 0:
                # outermost
                self.engine.message_log.add_message(
                    f"The attack strikes the {part_to_damage.name.lower()} for {amount} damage!"
                )
            else:
                pierced_part = impact_chain[i - 1]
                self.engine.message_log.add_message(
                    f"The attack pierces the {pierced_part.name.lower()}, damaging the {part_to_damage.name.lower()}!"
                )

            self.apply_damage_to_part(part_to_damage, amount)

    def resolve_hit_location(self, current_part: BodyPart) -> BodyPart:
        # recursively determine hit part based on coverage
        if not current_part.sub_parts:
            return current_part
        valid_sub_parts = [p for p in current_part.sub_parts if not p.is_destroyed]
        if not valid_sub_parts:
            return current_part
        sub_parts_total_coverage = sum(p.coverage for p in valid_sub_parts)
        parent_coverage = max(0.0, 1.0 - sub_parts_total_coverage)

        options = current_part.sub_parts + [current_part]
        weights = [p.coverage for p in current_part.sub_parts] + [parent_coverage]

        chosen = random.choices(options, weights=weights, k=1)[0]
        if chosen == current_part:
            return current_part
        else:
            return self.resolve_hit_location(chosen)

    def apply_damage_to_part(self, part: BodyPart, amount: int):
        if part.is_destroyed: return

        part.hp -= amount
        self.engine.message_log.add_message(f"The {part.name} is hit for {amount} damage.")

        if part.is_destroyed:
            self.engine.message_log.add_message(f"The {part.name} is destroyed!")
            # Kill sub-parts if parent is destroyed
            self._destroy_children(part)

    def _destroy_children(self, part: BodyPart):
        for sub in part.sub_parts:
            sub.hp = 0
            self._destroy_children(sub)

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

    def get_target_chances(self) -> Dict[str, float]:
        """
        Returns a dictionary of {part_name: percentage_chance}
        reflecting the CURRENT state of the body (skipping destroyed parts).
        """
        chances = {}
        # Start at the root part
        self._calculate_recursive_chances(self.root_parts[0], 1.0, chances)
        return chances

    def _calculate_recursive_chances(
        self, part: BodyPart, multiplier: float, chances: Dict[str, float]
    ):
        if part.is_destroyed:
            return

        # filter valid sub-parts
        valid_sub_parts = [p for p in part.sub_parts if not p.is_destroyed]

        # calculate what's left for the parent
        sub_parts_total_cov = sum(p.coverage for p in valid_sub_parts)
        parent_actual_cov = max(0.0, 1.0 - sub_parts_total_cov)

        #chance to hit this specific part (not its children) is the current branch multiplier times the parent's leftover coverage
        chances[part.name] = multiplier * parent_actual_cov

        # recursively calculate for children
        for sub in valid_sub_parts:
            # child's multiplier is the parent's branch chance * child's coverage
            self._calculate_recursive_chances(sub, multiplier * sub.coverage, chances)
