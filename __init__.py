from .nodes import (
    BackgroundChangerSelector,
    CameraAngleSelector,
    CameraTypeSelector,
    ClothesChangerSelector,
    FacialExpressionSelector,
    LightingSelector,
    PoseSelector,
)

NODE_CLASS_MAPPINGS = {
    "BackgroundChangerSelector": BackgroundChangerSelector,
    "CameraAngleSelector": CameraAngleSelector,
    "CameraTypeSelector": CameraTypeSelector,
    "ClothesChangerSelector": ClothesChangerSelector,
    "FacialExpressionSelector": FacialExpressionSelector,
    "LightingSelector": LightingSelector,
    "PoseSelector": PoseSelector,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "BackgroundChangerSelector": "Background Changer Selector",
    "CameraAngleSelector": "Camera Angle Selector",
    "CameraTypeSelector": "Camera Type Selector",
    "ClothesChangerSelector": "Clothes Changer Selector",
    "FacialExpressionSelector": "Facial Expression Selector",
    "LightingSelector": "Lighting Selector",
    "PoseSelector": "Pose Selector",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
