"""
logic/pause_state.py

Tracks how long the eyes have been continuously closed, and exposes
a simple OPEN / PAUSED state based on a configurable duration.

WHY THIS FILE EXISTS:
A single frame of "eyes closed" could just be a normal blink. We need
to distinguish a deliberate, sustained closure from a quick blink -
that distinction requires tracking TIME, which is exactly what this
file is responsible for. It has no dependency on cv2, mediapipe, or
the EAR formula - it only needs a boolean each frame.
"""

import time


class PauseState:
    """
    A simple two-state state machine: OPEN or PAUSED.

    Responsibilities:
    - Track how long eyes have been continuously closed
    - Switch to PAUSED once that duration crosses a threshold
    - Switch back to OPEN the instant eyes open again
    """

    def __init__(self, pause_trigger_seconds):
        """
        Args:
            pause_trigger_seconds (float): how many seconds eyes must
                stay continuously closed before we declare PAUSED.
        """
        self.pause_trigger_seconds = pause_trigger_seconds

        # is_paused is the single source of truth for "what state are we in?"
        self.is_paused = False

        # closed_since stores the timestamp when eyes FIRST closed in the
        # current closing streak. None means "eyes are currently open."
        self.closed_since = None

    def update(self, eyes_closed):
        """
        Call this once per frame with the latest "are eyes closed?" result.

        Args:
            eyes_closed (bool): True if EAR is currently below the
                eye-closed threshold this frame.

        Returns:
            bool: the current value of self.is_paused, for convenience
                  (callers can also just read pause_state.is_paused directly).
        """
        if eyes_closed:
            self._handle_eyes_closed()
        else:
            self._handle_eyes_open()

        return self.is_paused

    def _handle_eyes_closed(self):
        """Internal: logic to run when THIS frame reports eyes closed."""
        if self.closed_since is None:
            # This is the FIRST frame of a new closing streak.
            # Record the moment it started.
            self.closed_since = time.time()

        # How long have eyes been continuously closed, as of right now?
        elapsed = time.time() - self.closed_since

        if elapsed >= self.pause_trigger_seconds:
            self.is_paused = True

    def _handle_eyes_open(self):
        """Internal: logic to run when THIS frame reports eyes open."""
        # Eyes opened - reset everything. Any previous closed streak
        # is over, whether or not it had reached PAUSED.
        self.closed_since = None
        self.is_paused = False

    def seconds_closed(self):
        """
        Returns how many seconds eyes have been continuously closed
        right now (0.0 if eyes are currently open). Useful for display,
        e.g. showing a countdown like "closing... 1.4s".
        """
        if self.closed_since is None:
            return 0.0
        return time.time() - self.closed_since