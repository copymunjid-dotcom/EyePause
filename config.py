"""
config.py

Central place for all tunable constants used across EyePause.

WHY THIS FILE EXISTS:
Instead of scattering numbers like 0.2 or 30 throughout the codebase,
we define them here ONCE, with a name and a comment explaining what
they mean. Other files import this module and refer to these names.

If you ever need to "tune" the app (e.g., it's not detecting closed
eyes correctly), this is the ONLY file you should need to touch.
"""

# ---------------------------------------------------------
# CAMERA SETTINGS
# ---------------------------------------------------------

# Which camera to use. 0 is almost always your laptop's built-in webcam.
# If you have multiple cameras (e.g., a USB webcam), try 1, 2, etc.
CAMERA_INDEX = 0

# Requested resolution. The webcam may not support these exactly,
# but most drivers will get as close as possible.
FRAME_WIDTH = 640
FRAME_HEIGHT = 480


# ---------------------------------------------------------
# WINDOW / DISPLAY SETTINGS
# ---------------------------------------------------------

# The title shown on the OpenCV display window.
WINDOW_NAME = "EyePause"

# Key the user presses to quit the application.
# We check for this as a character, e.g. 'q'.
QUIT_KEY = "q"


# ---------------------------------------------------------
# EYE OPENNESS SETTINGS
# ---------------------------------------------------------

# This threshold defines the boundary between "open" and "closed" eyes.
# It will be compared against a calculated "openness score" (we'll build
# this math in logic/eye_openness.py).
#
# NOTE: This is a STARTING GUESS. We will tune this value later by
# actually watching the printed openness score while blinking on camera.
EYE_CLOSED_THRESHOLD = 0.21


# ---------------------------------------------------------
# PAUSE TIMING SETTINGS
# ---------------------------------------------------------

# How many seconds the eyes must stay continuously closed
# before we consider the user "paused" (i.e., not watching).
PAUSE_TRIGGER_SECONDS = 2.0


# ---------------------------------------------------------
# COLORS (in OpenCV's BGR format, NOT RGB!)
# ---------------------------------------------------------
# OpenCV uses (Blue, Green, Red) order — this trips up almost everyone
# coming from web/design backgrounds where RGB is standard.

COLOR_GREEN = (0, 255, 0)     # Used for "eyes open" / normal state
COLOR_RED = (0, 0, 255)       # Used for "eyes closed" / paused state
COLOR_WHITE = (255, 255, 255) # Used for general text