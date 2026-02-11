from bodypart import BodyPart
from components import consumable, equippable
from components.ai import HostileEnemy
from components.equipment import Equipment
from components.fighter import Fighter
from components.inventory import Inventory
from components.level import Level
from entity import Actor, Item

def create_humanoid_body():

    spine = BodyPart("Spine", hp=20, coverage=.05, is_internal=True)
    ribcage = BodyPart("Ribcage", hp=20, coverage=.05, is_internal=True)
    sternum = BodyPart("Sternum", hp=20, coverage=.02, is_internal=True)
    stomach = BodyPart("Stomach", hp=20, coverage=.03, is_internal=True, is_vital=True)
    heart = BodyPart("Heart", hp=10, coverage=.02, is_internal=True, is_vital=True)
    lung = BodyPart("Lung", 10, coverage=.05, is_internal=True, is_vital=True)
    kidney = BodyPart("Kidney", 10, coverage=.01, is_internal=True, is_vital=True)
    liver = BodyPart("Liver", 10, coverage=.02, is_internal=True, is_vital=True)
    shoulder = BodyPart("Shoulder", 30, coverage=.15)
    pelvis = BodyPart("Pelvis", 20, coverage=.025, is_internal=True)
    eye = BodyPart("Eye", 10, coverage=.1)
    ear = BodyPart("Ear", 10, coverage=.1)
    nose = BodyPart("Nose", 10, coverage=.1)
    tongue = BodyPart("Tongue", 5, coverage=.01)
    jaw = BodyPart("Jaw", 20, coverage=.15, sub_parts=[tongue])
    brain = BodyPart("Brain", 10, coverage=.8, is_internal=True, is_vital=True)
    skull = BodyPart("Skull", 20, coverage=.15, is_internal=True, sub_parts=[brain])
    head = BodyPart("Head", 25, coverage=.8, is_vital=True, sub_parts=[skull, eye, ear, nose, jaw])
    neck = BodyPart("Neck", hp=5, coverage=0.1, is_vital=True, sub_parts=[head])
    torso = BodyPart("Torso", hp=40, coverage=1, is_vital=True,
                     sub_parts=[neck, spine, ribcage, sternum, stomach, heart, lung, kidney, liver, shoulder, pelvis])

    return [torso]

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
