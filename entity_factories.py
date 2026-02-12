from bodypart import BodyPart
from components import consumable, equippable
from components.ai import HostileEnemy
from components.equipment import Equipment
from components.fighter import Fighter
from components.inventory import Inventory
from components.level import Level
from entity import Actor, Item

# balance around a pistol shot dealing 10 damage.
def create_humanoid_body():
    littletoe_l = BodyPart("Left Little Toe", hp=8, coverage=.04)
    littletoe_r = BodyPart("Right Little Toe", hp=8, coverage=.04)
    fourthtoe_l = BodyPart("Left Fourth Toe", hp=8, coverage=.05)
    fourthtoe_r = BodyPart("Right Fourth Toe", hp=8, coverage=.05)
    middletoe_l = BodyPart("Left Middle Toe", hp=8, coverage=.06)
    middletoe_r = BodyPart("Right Middle Toe", hp=8, coverage=.06)
    secondtoe_l = BodyPart("Left Second Toe", hp=8, coverage=.07)
    secondtoe_r = BodyPart("Right Second Toe", hp=8, coverage=.07)
    bigtoe_l = BodyPart("Left Big Toe", hp=8, coverage=.07)
    bigtoe_r = BodyPart("Right Big Toe", hp=8, coverage=.07)

    foot_l = BodyPart("Left Foot", hp=25, coverage=.1, sub_parts=[littletoe_l, fourthtoe_l, middletoe_l, secondtoe_l, bigtoe_l])
    foot_r = BodyPart("Right Foot", hp=25, coverage=.1, sub_parts=[littletoe_r, fourthtoe_r, middletoe_r, secondtoe_r, bigtoe_r])
    tibia_l = BodyPart("Left Tibia", hp=25, coverage=.1, is_internal=True)
    tibia_r = BodyPart("Right Tibia", hp=25, coverage=.1, is_internal=True)
    femur_l = BodyPart("Left Femur", hp=25, coverage=.1, is_internal=True)
    femur_r = BodyPart("Right Femur", hp=25, coverage=.1, is_internal=True)
    leg_l = BodyPart("Left Leg", hp=30, coverage=.15, sub_parts=[femur_l, tibia_l, foot_l])
    leg_r = BodyPart("Right Leg", hp=30, coverage=.15, sub_parts=[femur_r, tibia_r, foot_r])
    pinkyfinger_l = BodyPart("Left Pinky", hp=8, coverage=.06)
    pinkyfinger_r = BodyPart("Right Pinky", hp=8, coverage=.06)
    ringfinger_l = BodyPart("Left Ring Finger", hp=8, coverage=.07)
    ringfinger_r = BodyPart("Right Ring Finger", hp=8, coverage=.07)
    middlefinger_l = BodyPart("Left Middle Finger", hp=8, coverage=.08)
    middlefinger_r = BodyPart("Right Middle Finger", hp=8, coverage=.08)
    indexfinger_l = BodyPart("Left Index Finger", hp=8, coverage=.07)
    indexfinger_r = BodyPart("Right Index Finger", hp=8, coverage=.07)
    thumbfinger_l = BodyPart("Left Thumb", hp=8, coverage=.08)
    thumbfinger_r = BodyPart("Right Thumb", hp=8, coverage=.08)
    hand_l = BodyPart("Left Hand", hp=20, coverage=.15, sub_parts=[pinkyfinger_l, ringfinger_l, middlefinger_l, indexfinger_l, thumbfinger_l])
    hand_r = BodyPart("Right Hand", hp=20, coverage=.15, sub_parts=[pinkyfinger_r, ringfinger_r, middlefinger_r, indexfinger_r, thumbfinger_r])
    radius_l = BodyPart("Left Radius", hp=20, coverage=.1, is_internal=True)
    radius_r = BodyPart("Right Radius", hp=20, coverage=.1, is_internal=True)
    humerus_l = BodyPart("Left Humerus", hp=20, coverage=.1, is_internal=True)
    humerus_r = BodyPart("Right Humerus", hp=20, coverage=.1, is_internal=True)
    arm_l = BodyPart("Left Arm", hp=20, coverage=.75, sub_parts=[hand_l, radius_l, humerus_l])
    arm_r = BodyPart("Right Arm", hp=20, coverage=.75, sub_parts=[hand_r, radius_r, humerus_r])
    clavicle_l = BodyPart("Left Clavicle", hp=20, coverage=.1, is_internal=True)
    clavicle_r = BodyPart("Right Clavicle", hp=20, coverage=.1, is_internal=True)
    spine = BodyPart("Spine", hp=20, coverage=.025, is_internal=True)
    ribcage = BodyPart("Ribcage", hp=20, coverage=.03, is_internal=True)
    sternum = BodyPart("Sternum", hp=20, coverage=.015, is_internal=True)
    stomach = BodyPart("Stomach", hp=20, coverage=.025, is_internal=True, is_vital=True)
    heart = BodyPart("Heart", hp=10, coverage=.02, is_internal=True, is_vital=True)
    lung_l = BodyPart("Left Lung", 10, coverage=.025, is_internal=True, is_vital=True)
    lung_r = BodyPart("Right Lung", 10, coverage=.025, is_internal=True, is_vital=True)
    kidney = BodyPart("Kidney", 10, coverage=.015, is_internal=True, is_vital=True)
    liver = BodyPart("Liver", 10, coverage=.02, is_internal=True, is_vital=True)
    shoulder_l = BodyPart("Left Shoulder", 30, coverage=.15, sub_parts=[arm_l, clavicle_l])
    shoulder_r = BodyPart("Right Shoulder", 30, coverage=.15, sub_parts=[arm_r, clavicle_r])
    pelvis = BodyPart("Pelvis", 20, coverage=.025, is_internal=True)
    eye_l = BodyPart("Left Eye", 10, coverage=.05)
    eye_r = BodyPart("Right Eye", 10, coverage=.05)
    ear_l = BodyPart("Left Ear", 10, coverage=.05)
    ear_r = BodyPart("Right Ear", 10, coverage=.05)
    nose = BodyPart("Nose", 10, coverage=.1)
    tongue = BodyPart("Tongue", 5, coverage=.01, is_internal=True)
    jaw = BodyPart("Jaw", 20, coverage=.15, sub_parts=[tongue])
    brain = BodyPart("Brain", 10, coverage=.8, is_internal=True, is_vital=True)
    skull = BodyPart("Skull", 25, coverage=.15, is_internal=True, sub_parts=[brain])
    head = BodyPart("Head", 25, coverage=.8, is_vital=True, sub_parts=[skull, eye_l, eye_r, ear_l, ear_r, nose, jaw])
    neck = BodyPart("Neck", hp=25, coverage=0.1, is_vital=True, sub_parts=[head])
    torso = BodyPart("Torso", hp=40, coverage=1, is_vital=True,
                     sub_parts=[neck, spine, ribcage, sternum, stomach, heart, lung_l, lung_r, kidney, liver, shoulder_l, shoulder_r, pelvis, leg_l, leg_r])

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
