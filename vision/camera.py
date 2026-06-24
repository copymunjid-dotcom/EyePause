"""
vision/camera.py

Wraps OpenCV's webcam access behind a simple, beginner-friendly interface.

WHY THIS FILE EXISTS:
Other parts of the app (main.py, etc.) should not need to know HOW we
talk to the webcam (OpenCV's VideoCapture API, in this case). They should
only need to know: "give me a frame" and "I'm done, close the camera."

This is the ONLY file in the project that should ever call
cv2.VideoCapture directly. If we ever swap to a different camera source
(e.g., an Android camera API later), this is the only file we'd rewrite.
"""

import cv2
import config


class Camera:
    """
    A simple wrapper around OpenCV's VideoCapture.

    Responsibilities:
    - Open the webcam
    - Provide frames one at a time
    - Release the webcam when finished
    """

    def __init__(self, camera_index=config.CAMERA_INDEX):
        # cv2.VideoCapture is OpenCV's tool for talking to a camera device.
        # We store it as self.capture so other methods in this class can use it.
        self.capture = cv2.VideoCapture(camera_index)

        # Ask the camera to use our configured resolution.
        # NOTE: the camera may ignore this if it doesn't support that exact size.
        self.capture.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
        self.capture.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)

        # If the camera didn't open successfully, fail LOUDLY and clearly now,
        # rather than letting the program crash confusingly later.
        if not self.capture.isOpened():
            raise RuntimeError(
                f"Could not open camera at index {camera_index}. "
                "Check that no other app is using the webcam, "
                "and that CAMERA_INDEX in config.py is correct."
            )

    def read_frame(self):
        """
        Grabs a single frame from the webcam.

        Returns:
            frame (numpy.ndarray): The captured image, in BGR color format.

        Raises:
            RuntimeError: if the frame could not be read (e.g., camera
                          was disconnected).
        """
        # self.capture.read() returns two things:
        #   success -> True/False, did we actually get a frame?
        #   frame   -> the image itself (or None if success is False)
        success, frame = self.capture.read()

        if not success:
            raise RuntimeError("Failed to read frame from camera.")

        return frame

    def release(self):
        """
        Releases the webcam so other applications can use it.
        MUST be called when the program is done with the camera.
        """
        self.capture.release()