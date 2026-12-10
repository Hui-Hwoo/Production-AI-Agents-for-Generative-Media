"""Homework 1 idea: 10 solo-trip photo poses, as a reference for taking photos alone.

Every prompt shares the same traveler, outfit and photo style, so the only thing
that changes between images is the pose and the place. Edit TRAVELER to describe
yourself; keep it free of real people, brands and known characters.
"""

TRAVELER = (
    "the same young solo traveler with shoulder-length black hair, "
    "wearing a cream linen shirt, olive cargo trousers, white sneakers "
    "and a small tan crossbody bag"
)

STYLE = (
    "Full-body travel photograph, natural soft daylight, warm film tones, "
    "shallow depth of field, clean composition with space around the person, "
    "realistic proportions, no text, no logos, no watermark"
)

# (id, Chinese label, scene and pose)
POSES = [
    (
        "01-back-view",
        "背影远眺",
        "standing with their back to the camera on a cliffside viewpoint, "
        "looking out over a wide turquoise bay, hands relaxed at their sides",
    ),
    (
        "02-look-back",
        "回眸一瞥",
        "walking away from the camera along a narrow cobblestone alley with "
        "pastel houses, glancing back over one shoulder with a soft smile",
    ),
    (
        "03-sit-steps",
        "台阶侧坐",
        "sitting sideways on old stone steps, one knee raised, one arm resting "
        "on the knee, looking away from the camera toward the street",
    ),
    (
        "04-walk-toward",
        "迎面走来",
        "walking toward the camera mid-stride on a sunny city sidewalk, "
        "one hand adjusting a straw hat, looking down and smiling",
    ),
    (
        "05-railing",
        "倚靠栏杆",
        "leaning forward with both elbows on a white seaside railing, "
        "body turned three-quarters away, gazing at sailboats on the sea",
    ),
    (
        "06-cafe-window",
        "咖啡窗边",
        "sitting at a small table by a cafe window, holding a coffee cup "
        "with both hands, looking out of the window, side profile",
    ),
    (
        "07-arms-open",
        "张开双臂",
        "standing on a green hilltop seen from behind, arms stretched wide "
        "open toward rolling mountains and a big sky",
    ),
    (
        "08-suitcase",
        "行李箱小坐",
        "sitting on a vintage suitcase on an empty train platform, "
        "legs crossed, reading a paper ticket, an old train in the background",
    ),
    (
        "09-doorway-frame",
        "门框框景",
        "standing in a tall stone archway, one shoulder leaning against the "
        "frame, arms loosely crossed, framed by the arch, looking to the side",
    ),
    (
        "10-map",
        "低头看地图",
        "standing at a quiet street corner, holding an unfolded paper map "
        "with both hands, looking down at it, candid unposed moment",
    ),
]


def build_prompt(scene: str) -> str:
    return f"{STYLE}. A photo of {TRAVELER}, {scene}."


PROMPTS = [(pid, label, build_prompt(scene)) for pid, label, scene in POSES]

if __name__ == "__main__":
    for pid, label, prompt in PROMPTS:
        print(f"[{pid}] {label}\n{prompt}\n")
