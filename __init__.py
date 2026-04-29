from .nodes import CameraAngleSelector, FacialExpressionSelector, PoseSelector

NODE_CLASS_MAPPINGS = {
    "CameraAngleSelector": CameraAngleSelector,
    "FacialExpressionSelector": FacialExpressionSelector,
    "PoseSelector": PoseSelector,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "CameraAngleSelector": "Camera Angle Selector",
    "FacialExpressionSelector": "Facial Expression Selector",
    "PoseSelector": "Pose Selector",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
