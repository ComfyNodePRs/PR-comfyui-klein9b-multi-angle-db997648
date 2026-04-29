import random

DIRECTIONS = (
    "front view",
    "front-right quarter view",
    "right side view",
    "back-right quarter view",
    "back view",
    "back-left quarter view",
    "left side view",
    "front-left quarter view",
)
VERTICAL_ANGLES = ("low-angle", "eye-level", "elevated", "high-angle")
SHOT_SIZES = ("close-up", "medium shot", "wide shot")


class CameraAngleSelector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "direction": (("random", *DIRECTIONS), {"default": "front view"}),
                "vertical_angle": (("random", *VERTICAL_ANGLES), {"default": "eye-level"}),
                "shot_size": (("random", *SHOT_SIZES), {"default": "medium shot"}),
                "prefix": ("STRING", {"default": "Change camera angle to ", "multiline": False}),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xFFFFFFFFFFFFFFFF}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "build"
    CATEGORY = "prompt/camera"

    def build(self, direction, vertical_angle, shot_size, prefix, seed):
        rng = random.Random(seed)
        if direction == "random":
            direction = rng.choice(DIRECTIONS)
        if vertical_angle == "random":
            vertical_angle = rng.choice(VERTICAL_ANGLES)
        if shot_size == "random":
            shot_size = rng.choice(SHOT_SIZES)
        return (f"{prefix}{direction} {vertical_angle} shot {shot_size}",)
