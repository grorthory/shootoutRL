from __future__ import annotations

from typing import TYPE_CHECKING
import lzma
import pickle

from tcod.console import Console
from tcod.map import compute_fov

from message_log import MessageLog
import exceptions
import render_functions

if TYPE_CHECKING:
    from entity import Actor
    from game_map import GameMap, GameWorld


class Engine:
    game_map: GameMap
    game_world: GameWorld

    def __init__(self, player: Actor):
        self.message_log = MessageLog()
        self.mouse_location = (0, 0)
        self.player = player

    def handle_turns(self) -> None:
        # While the player doesn't have enough energy (100) to act...
        while self.player.energy < 100:
            # 1. Every actor on the map gains energy based on their speed
            for entity in self.game_map.actors:
                entity.energy += entity.speed

                # 2. If an NPC reaches 100 energy, they act immediately
                if entity is not self.player and entity.energy >= 100:
                    if entity.ai:
                        try:
                            # We don't have an action object here, so we call the AI directly
                            entity.ai.perform()
                        except exceptions.Impossible:
                            pass

                            # Subtract the cost (usually 100 for NPCs in simple systems)
                    entity.energy -= 100
            # in case for some reason the player speed is 0
            if self.player.speed <= 0:
                self.player.speed = 1

    def update_fov(self) -> None:
        """Recompute the visible area based on the players point of view."""
        self.game_map.visible[:] = compute_fov(
            self.game_map.tiles["transparent"],
            (self.player.x, self.player.y),
            radius=8,
        )
        # If a tile is "visible" it should be added to "explored".
        self.game_map.explored |= self.game_map.visible

    def render(self, console: Console) -> None:
        self.game_map.render(console)

        self.message_log.render(console=console, x=21, y=45, width=40, height=5)

        render_functions.render_bar(
            console=console,
            current_value=self.player.fighter.hp,
            maximum_value=self.player.fighter.max_hp,
            total_width=20,
        )

        render_functions.render_dungeon_level(
            console=console,
            dungeon_level=self.game_world.current_floor,
            location=(0, 47),
        )

        render_functions.render_names_at_mouse_location(console=console, x=21, y=44, engine=self)

    def save_as(self, filename: str) -> None:
        """Save this Engine instance as a compressed file."""
        save_data = lzma.compress(pickle.dumps(self))
        with open(filename, "wb") as f:
            f.write(save_data)
