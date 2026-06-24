"""
output/logger.py

Records timestamped events to the console and (optionally) to a log file.

WHY THIS FILE EXISTS:
Without logging, the only evidence of what EyePause "saw" and decided
exists for a split second on screen, then vanishes. This file creates
a permanent, timestamped trail of meaningful events - useful for
debugging, reviewing behavior, and (later) analytics.

This file is intentionally generic: it doesn't know what "eyes" or
"EAR" are. It just logs whatever message it's given. This keeps it
reusable for ANY future event type, not just eye-related ones.
"""

import datetime


class EventLogger:
    """
    Logs timestamped events to the console, and optionally to a file.

    Responsibilities:
    - Format every event with a consistent timestamp
    - Print to console
    - Append to a log file, if one was configured
    """

    def __init__(self, log_file_path=None):
        """
        Args:
            log_file_path (str or None): path to a .log/.txt file to
                append events to. If None, only console output happens.
        """
        self.log_file_path = log_file_path

    def log(self, message):
        """
        Records one event.

        Args:
            message (str): a short, human-readable description of
                what happened, e.g. "PAUSE triggered" or "Resumed".
        """
        timestamp = self._current_timestamp()
        formatted_line = f"[{timestamp}] {message}"

        # Always print to console - this is our primary, immediate feedback.
        print(formatted_line)

        # If a log file was configured, also append the line there.
        if self.log_file_path is not None:
            self._write_to_file(formatted_line)

    def _current_timestamp(self):
        """Returns the current time as a readable string, e.g. '2024-06-01 14:32:07'."""
        now = datetime.datetime.now()
        return now.strftime("%Y-%m-%d %H:%M:%S")

    def _write_to_file(self, line):
        """
        Appends one line to the log file.

        We open/close the file on EVERY call, rather than keeping it
        open for the program's whole lifetime. This is slightly less
        "efficient" but much safer for a beginner project: if the
        program crashes unexpectedly, we don't lose buffered log lines
        that were never flushed to disk.
        """
        # "a" mode = append. Creates the file if it doesn't exist yet,
        # otherwise adds to the end without erasing previous content.
        with open(self.log_file_path, "a") as log_file:
            log_file.write(line + "\n")