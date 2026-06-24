"""
logic/eye_openness.py

Pure math: converts 6 eye landmark points into a single "openness"
score using the Eye Aspect Ratio (EAR) formula.

WHY THIS FILE EXISTS:
This file deliberately has ZERO dependencies on cv2, mediapipe, or the
camera. It only does geometry. This means we can test it completely
with fake, hand-crafted coordinates - no webcam or face required.

Reference: Soukupova & Cech, "Real-Time Eye Blink Detection using
Facial Landmarks" (2016) - the original paper proposing this formula.
"""

import math


def _distance(point_a, point_b):
    """
    Calculates the straight-line (Euclidean) distance between two points.

    Args:
        point_a, point_b: (x, y, z) tuples. We only use x and y here -
                           z (depth) isn't needed for this 2D measurement.

    Returns:
        float: the distance between the two points, in pixels.

    NOTE: The leading underscore in "_distance" is a Python convention
    meaning "this is a private helper, only meant to be used inside this
    file." Other files should use calculate_ear() instead.
    """
    x1, y1 = point_a[0], point_a[1]
    x2, y2 = point_b[0], point_b[1]

    # Pythagorean theorem: distance = sqrt((x2-x1)^2 + (y2-y1)^2)
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def calculate_ear(eye_points):
    """
    Calculates the Eye Aspect Ratio (EAR) for one eye.

    Args:
        eye_points (list): Exactly 6 (x, y, z) tuples, in this fixed order:
            [left_corner, top_left, top_right, right_corner,
             bottom_right, bottom_left]
            (This matches the order produced by eye_extractor.py)

    Returns:
        float: the EAR value. Roughly 0.25-0.35 when open,
               dropping toward 0.05-0.15 when closed.
    """
    if len(eye_points) != 6:
        raise ValueError(
            f"calculate_ear() requires exactly 6 points, got {len(eye_points)}."
        )

    p1, p2, p3, p4, p5, p6 = eye_points

    # Vertical distances (top eyelid to bottom eyelid, at two spots)
    vertical_1 = _distance(p2, p6)
    vertical_2 = _distance(p3, p5)

    # Horizontal distance (corner to corner of the eye)
    horizontal = _distance(p1, p4)

    # Guard against division by zero - this would only happen if landmark
    # detection glitched and returned two identical corner points.
    if horizontal == 0:
        return 0.0

    ear = (vertical_1 + vertical_2) / (2.0 * horizontal)
    return ear


def calculate_average_ear(left_eye_points, right_eye_points):
    """
    Calculates the average EAR across both eyes.

    WHY AVERAGE BOTH EYES?
    Using both eyes (rather than just one) makes the measurement more
    robust - if one eye's landmarks are slightly noisy in a given frame
    (e.g., due to a weird angle), the other eye balances it out.

    Args:
        left_eye_points (list): 6 points for the left eye.
        right_eye_points (list): 6 points for the right eye.

    Returns:
        float: the average EAR of both eyes.
    """
    left_ear = calculate_ear(left_eye_points)
    right_ear = calculate_ear(right_eye_points)
    return (left_ear + right_ear) / 2.0