"""
output/playback_controller.py

Controls external video playback by simulating spacebar key presses -
the universal play/pause hotkey for most video players (YouTube,
VLC, Windows Media Player, etc.).

WHY THIS FILE EXISTS:
This is the ONLY file in the project that reaches outside our own
program and affects the real world (sending OS-level keystrokes).
Keeping that responsibility isolated here means if we ever swap to a
more robust method (e.g., VLC's HTTP API), this is the only file
we'd need to change - main.py and everything upstream stays untouched.

IMPORTANT LIMITATION (by design choice, not a bug):
Spacebar TOGGLES play/pause - there's no separate "play" command and
"pause" command for arbitrary players. This means we must track our
OWN belief about whether the video is playing, and only send a toggle
when that belief needs to change. If the user manually pauses/plays
the video themselves outside of EyePause, our belief can become wrong
("desynced") until the next transition resets it. This tradeoff was
chosen deliberately for simplicity and universal player support.
"""

import pyautogui


class PlaybackController:
    """
    Sends simulated spacebar presses to toggle video playback,
    based on transitions in a "should be playing" boolean.

    Responsibilities:
    - Track an internal belief about current playback state
    - Send exactly ONE toggle keypress per transition, never every frame
    """

    def __init__(self):
        # Our BELIEF about whether the video is currently playing.
        # We start assuming "playing", since that's the natural starting
        # state when a user begins watching something.
        self.believes_playing = True

    def update(self, should_be_playing):
        """
        Call this once per frame.

        Args:
            should_be_playing (bool): True if eyes are open (video should
                play), False if eyes have been closed long enough to pause.
        """
        # Only act if our belief disagrees with what SHOULD be happening.
        # This is the same "transition detection" pattern used in
        # main.py for logging - we never want to toggle every frame.
        if should_be_playing and not self.believes_playing:
            self._toggle()
            self.believes_playing = True

        elif not should_be_playing and self.believes_playing:
            self._toggle()
            self.believes_playing = False

    def _toggle(self):
        """
        Sends one simulated spacebar press.

        NOTE: This affects whichever window currently has OS focus -
        it has no way of knowing if that's actually a video player.
        """
        pyautogui.press("space")