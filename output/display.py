"""
output/display.py

Handles all visual drawing onto frames for human viewing: facial
landmarks, eye highlights, EAR value, and pause/open status.

WHY THIS FILE EXISTS:
Drawing/display logic was previously scattered as "temporary" code
directly inside main.py. This file consolidates ALL of that into one
place, so main.py can focus purely on orchestrating the pipeline.

This file only DRAWS what it's told - it never calculates or decides
anything. It receives already-computed values (landmarks, EAR, state).
"""

import cv2
import config


def draw_face_mesh(frame, landmarks):
    """
    Draws every facial landmark as a small green dot.

    Args:
        frame (numpy.ndarray): the frame to draw on (modified in-place).
        landmarks (list): full list of (x, y, z) tuples from FaceMeshDetector.
    """
    for (x, y, z) in landmarks:
        cv2.circle(frame, (x, y), radius=1, color=config.COLOR_GREEN, thickness=-1)


def draw_eyes(frame, eyes):
    """
    Draws the extracted eye landmarks (left and right) as red dots,
    on top of the face mesh, so they stand out clearly.

    Args:
        frame (numpy.ndarray): the frame to draw on.
        eyes (dict): {"left": [...], "right": [...]} from extract_eyes().
    """
    for (x, y, z) in eyes["left"]:
        cv2.circle(frame, (x, y), radius=2, color=config.COLOR_RED, thickness=-1)

    for (x, y, z) in eyes["right"]:
        cv2.circle(frame, (x, y), radius=2, color=config.COLOR_RED, thickness=-1)


def draw_ear_value(frame, ear_value):
    """
    Draws the current EAR (Eye Aspect Ratio) value as text, top-left.

    Args:
        frame (numpy.ndarray): the frame to draw on.
        ear_value (float): the current average EAR score.
    """
    text = f"EAR: {ear_value:.3f}"
    cv2.putText(
        frame, text, (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX, 1, config.COLOR_WHITE, 2,
    )


def draw_status(frame, pause_state):
    """
    Draws the current OPEN/PAUSED status as colored text, below the
    EAR value.

    Args:
        frame (numpy.ndarray): the frame to draw on.
        pause_state (PauseState): the current pause state object.
    """
    if pause_state.is_paused:
        text, color = "PAUSED", config.COLOR_RED
    else:
        text, color = "OPEN", config.COLOR_GREEN

    cv2.putText(
        frame, text, (10, 70),
        cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2,
    )


def draw_no_face_warning(frame):
    """
    Draws a warning when no face is detected, so the user understands
    why nothing else is being shown/updated.

    Args:
        frame (numpy.ndarray): the frame to draw on.
    """
    cv2.putText(
        frame, "No face detected", (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX, 1, config.COLOR_WHITE, 2,
    )


def render_frame(frame, landmarks, eyes, ear_value, pause_state):
    """
    The single entry point other files should use: draws EVERYTHING
    relevant onto the frame in the correct order/layering.

    This is the only function main.py needs to call - it doesn't need
    to know about the individual draw_* functions above at all.

    Args:
        frame (numpy.ndarray): the frame to draw on.
        landmarks (list or None): full landmark list, or None if no face.
        eyes (dict or None): {"left": [...], "right": [...]}, or None.
        ear_value (float or None): current EAR score, or None.
        pause_state (PauseState): the current pause state object.

    Returns:
        numpy.ndarray: the same frame, now with drawings applied.
    """
    if landmarks is None:
        draw_no_face_warning(frame)
        return frame

    draw_face_mesh(frame, landmarks)
    draw_eyes(frame, eyes)
    draw_ear_value(frame, ear_value)
    draw_status(frame, pause_state)

    return frame