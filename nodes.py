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

EXPRESSIONS = (
    "neutral", "smile", "big smile", "laughing", "smirk", "frown", "sad", "crying",
    "angry", "surprised", "shocked", "scared", "disgusted", "confused", "winking", "pouting",
)

POSES = (
    "standing", "sitting", "kneeling", "crouching", "lying down", "walking", "running", "jumping",
    "arms crossed", "hands on hips", "arms raised", "leaning forward", "leaning back",
    "looking over shoulder", "T-pose", "contrapposto",
)

LIGHTING = (
    "soft natural light", "harsh sunlight", "golden hour", "blue hour", "overcast daylight",
    "studio lighting", "rim lighting", "backlight", "side lighting", "top-down lighting",
    "low-key lighting", "high-key lighting", "neon lighting", "candlelight", "moonlight",
    "dramatic chiaroscuro",
)

CAMERA_TYPES = (
    "DSLR", "mirrorless camera", "smartphone camera", "film camera", "vintage 35mm film",
    "Polaroid instant camera", "GoPro action camera", "drone camera", "security camera",
    "webcam", "cinema camera", "medium format camera", "large format camera",
    "disposable camera", "IMAX camera", "anamorphic lens",
)

_SEED = ("INT", {"default": 0, "min": 0, "max": 0xFFFFFFFFFFFFFFFF})
_PREVIOUS = ("STRING", {"default": "", "forceInput": True})


def _build_prompt(prefix: str, body: str, previous: str, separator: str) -> str:
    own = f"{prefix}{body}"
    return f"{previous}{separator}{own}" if previous else own


def _resolve(rng: random.Random, value: str, choices: tuple) -> str:
    return rng.choice(choices) if value == "random" else value


class CameraAngleSelector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "direction": (("random", *DIRECTIONS), {"default": "front view"}),
                "vertical_angle": (("random", *VERTICAL_ANGLES), {"default": "eye-level"}),
                "shot_size": (("random", *SHOT_SIZES), {"default": "medium shot"}),
                "prefix": ("STRING", {"default": "Change camera angle to ", "multiline": False}),
                "separator": ("STRING", {"default": ", ", "multiline": False}),
                "seed": _SEED,
            },
            "optional": {"previous_prompt": _PREVIOUS},
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "build"
    CATEGORY = "prompt/camera"

    def build(self, direction, vertical_angle, shot_size, prefix, separator, seed, previous_prompt=""):
        rng = random.Random(seed)
        direction = _resolve(rng, direction, DIRECTIONS)
        vertical_angle = _resolve(rng, vertical_angle, VERTICAL_ANGLES)
        shot_size = _resolve(rng, shot_size, SHOT_SIZES)
        body = f"{direction} {vertical_angle} shot {shot_size}"
        return (_build_prompt(prefix, body, previous_prompt, separator),)


class FacialExpressionSelector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "expression": (("random", *EXPRESSIONS), {"default": "neutral"}),
                "prefix": ("STRING", {"default": "Change facial expression to ", "multiline": False}),
                "separator": ("STRING", {"default": ", ", "multiline": False}),
                "seed": _SEED,
            },
            "optional": {"previous_prompt": _PREVIOUS},
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "build"
    CATEGORY = "prompt/character"

    def build(self, expression, prefix, separator, seed, previous_prompt=""):
        rng = random.Random(seed)
        expression = _resolve(rng, expression, EXPRESSIONS)
        return (_build_prompt(prefix, expression, previous_prompt, separator),)


class PoseSelector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "pose": (("random", *POSES), {"default": "standing"}),
                "prefix": ("STRING", {"default": "Change pose to ", "multiline": False}),
                "separator": ("STRING", {"default": ", ", "multiline": False}),
                "seed": _SEED,
            },
            "optional": {"previous_prompt": _PREVIOUS},
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "build"
    CATEGORY = "prompt/character"

    def build(self, pose, prefix, separator, seed, previous_prompt=""):
        rng = random.Random(seed)
        pose = _resolve(rng, pose, POSES)
        return (_build_prompt(prefix, pose, previous_prompt, separator),)


class LightingSelector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "lighting": (("random", *LIGHTING), {"default": "soft natural light"}),
                "prefix": ("STRING", {"default": "Change lighting to ", "multiline": False}),
                "separator": ("STRING", {"default": ", ", "multiline": False}),
                "seed": _SEED,
            },
            "optional": {"previous_prompt": _PREVIOUS},
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "build"
    CATEGORY = "prompt/scene"

    def build(self, lighting, prefix, separator, seed, previous_prompt=""):
        rng = random.Random(seed)
        lighting = _resolve(rng, lighting, LIGHTING)
        return (_build_prompt(prefix, lighting, previous_prompt, separator),)


class CameraTypeSelector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "camera_type": (("random", *CAMERA_TYPES), {"default": "DSLR"}),
                "prefix": ("STRING", {"default": "Change camera type to ", "multiline": False}),
                "separator": ("STRING", {"default": ", ", "multiline": False}),
                "seed": _SEED,
            },
            "optional": {"previous_prompt": _PREVIOUS},
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "build"
    CATEGORY = "prompt/camera"

    def build(self, camera_type, prefix, separator, seed, previous_prompt=""):
        rng = random.Random(seed)
        camera_type = _resolve(rng, camera_type, CAMERA_TYPES)
        return (_build_prompt(prefix, camera_type, previous_prompt, separator),)
