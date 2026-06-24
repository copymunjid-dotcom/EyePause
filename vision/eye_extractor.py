"""
vision/eye_extractor.py

Extracts just the eye-related landmarks out of MediaPipe's full
468-point face mesh.

WHY THIS FILE EXISTS:
face_mesh_detector.py knows nothing about "eyes" - it just returns ALL
facial landmarks. This file is the ONLY place in the project that knows
WHICH specific landmark index numbers correspond to the eyes.

If MediaPipe changes its landmark indexing, or we want to try different
eye points, we only need to edit this one file.
"""

# These index numbers come from MediaPipe's official Face Mesh landmark
# map (a 468-point diagram published by MediaPipe/Google). Each number
# below tells us "which position, out of 468, sits on this part of the eye."
#
# Order matters! We deliberately list each eye's points in this order:
# [left_corner, top_left, top_right, right_corner, bottom_right, bottom_left]
# This consistent order is required for the Eye Aspect Ratio formula
# we will build in the NEXT file (logic/eye_openness.py).

LEFT_EYE_INDICES = [33, 160, 158, 133, 153, 144]
RIGHT_EYE_INDICES = [362, 385, 387, 263, 373, 380]


def extract_eye_landmarks(all_landmarks, eye_indices):
    """
    Pulls out the landmarks for ONE eye from the full landmark list.

    Args:
        all_landmarks (list): The full list of 468 (x, y, z) tuples,
                               as returned by FaceMeshDetector.process().
        eye_indices (list): Which index positions belong to this eye
                             (e.g., LEFT_EYE_INDICES).

    Returns:
        list of (x, y, z) tuples - just this eye's 6 points, in the
        same fixed order as eye_indices.
    """
    return [all_landmarks[i] for i in eye_indices]


def extract_eyes(all_landmarks):
    """
    Convenience function: extracts BOTH eyes at once.

    Args:
        all_landmarks (list): The full list of 468 (x, y, z) tuples.

    Returns:
        dict with two keys:
            "left"  -> list of 6 (x, y, z) tuples for the left eye
            "right" -> list of 6 (x, y, z) tuples for the right eye
    """
    left_eye = extract_eye_landmarks(all_landmarks, LEFT_EYE_INDICES)
    right_eye = extract_eye_landmarks(all_landmarks, RIGHT_EYE_INDICES)

    return {
        "left": left_eye,
        "right": right_eye,
    }