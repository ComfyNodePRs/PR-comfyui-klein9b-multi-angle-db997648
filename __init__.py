from .nodes import (
    BackgroundChangerSelector,
    CameraAngleSelector,
    CameraTypeSelector,
    FacialExpressionSelector,
    LightingSelector,
    PoseSelector,
)

NODE_CLASS_MAPPINGS = {
    "BackgroundChangerSelector": BackgroundChangerSelector,
    "CameraAngleSelector": CameraAngleSelector,
    "CameraTypeSelector": CameraTypeSelector,
    "FacialExpressionSelector": FacialExpressionSelector,
    "LightingSelector": LightingSelector,
    "PoseSelector": PoseSelector,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "BackgroundChangerSelector": "Background Changer Selector",
    "CameraAngleSelector": "Camera Angle Selector",
    "CameraTypeSelector": "Camera Type Selector",
    "FacialExpressionSelector": "Facial Expression Selector",
    "LightingSelector": "Lighting Selector",
    "PoseSelector": "Pose Selector",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
