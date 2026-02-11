from bodypart import BodyPart
from components import consumable, equippable
from components.ai import HostileEnemy
from components.equipment import Equipment
from components.fighter import Fighter
from components.inventory import Inventory
from components.level import Level
from entity import Actor, Item

def create_humanoid_body():
    brain = BodyPart("Brain", hp=5, is_vital = True)
    eyes = BodyPart("Eyes", hp=2)
    heart = BodyPart("Heart", hp=10, is_vital=True)

    #root parts
    head = BodyPart("Head",  hp = 15, is_vital=True, sub_parts=[brain, eyes])
    torso = BodyPart("Torso", hp=30, is_vital=True, sub_parts=[heart])
    l_arm = BodyPart("Left Arm", hp=15)
    r_arm = BodyPart("Right Arm", hp=15)
    l_leg = BodyPart("Left Leg", hp=10)
    r_leg = BodyPart("Right Leg", hp=10)

    return [head, torso, l_arm, r_arm]

player = Actor(
    char="@",
    color=(255, 255, 255),
    name="Player",
    ai_cls=HostileEnemy,
    equipment=Equipment(),
    fighter=Fighter(create_humanoid_body()),
    inventory=Inventory(capacity=26),
    level=Level(level_up_base=200),
)

scum = Actor(
    char="S",
    color=(0, 127, 0),
    name="Scum",
    ai_cls=HostileEnemy,
    equipment=Equipment(),
    fighter=Fighter(create_humanoid_body()),
    inventory=Inventory(capacity=0),
    level=Level(xp_given=100),
    speed = 100
)

confusion_scroll = Item(
    char="~",
    color=(207, 63, 255),
    name="Confusion Scroll",
    consumable=consumable.ConfusionConsumable(number_of_turns=10),
)
fireball_scroll = Item(
    char="~",
    color=(255, 0, 0),
    name="Fireball Scroll",
    consumable=consumable.FireballDamageConsumable(damage=12, radius=3),
)
health_potion = Item(
    char="!",
    color=(127, 0, 255),
    name="Health Potion",
    consumable=consumable.HealingConsumable(amount=4),
)
lightning_scroll = Item(
    char="~",
    color=(255, 255, 0),
    name="Lightning Scroll",
    consumable=consumable.LightningDamageConsumable(damage=20, maximum_range=5),
)

dagger = Item(char="/", color=(0, 191, 255), name="Dagger", equippable=equippable.Dagger())

sword = Item(char="/", color=(0, 191, 255), name="Sword", equippable=equippable.Sword())

leather_armor = Item(
    char="[",
    color=(139, 69, 19),
    name="Leather Armor",
    equippable=equippable.LeatherArmor(),
)

chain_mail = Item(char="[", color=(139, 69, 19), name="Chain Mail", equippable=equippable.ChainMail())
