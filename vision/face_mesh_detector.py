"""
vision/face_mesh_detector.py

Wraps MediaPipe's Face Mesh model behind a simple interface.

WHY THIS FILE EXISTS:
MediaPipe has its own API conventions (normalized coordinates, specific
object types, etc.). Other files in this project shouldn't need to learn
MediaPipe's API directly. They should just be able to ask:
"here's a frame, give me the face landmarks as plain pixel coordinates."

This is the ONLY file that should ever import mediapipe.
"""

import mediapipe as mp


class FaceMeshDetector:
    """
    Detects facial landmarks in a frame using MediaPipe Face Mesh.

    Responsibilities:
    - Initialize the MediaPipe Face Mesh model
    - Process a frame and return landmarks in PIXEL coordinates
    - Return None cleanly when no face is found
    """

    def __init__(self, max_num_faces=1, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        # mp.solutions.face_mesh is MediaPipe's pre-built Face Mesh module.
        self.mp_face_mesh = mp.solutions.face_mesh

        # This creates the actual model object we'll run on each frame.
        #
        # max_num_faces=1        -> we only care about ONE face (the user).
        #                           Limiting this also makes processing faster.
        # min_detection_confidence -> how sure the model must be that a face
        #                           exists before reporting it (0.0 - 1.0).
        # min_tracking_confidence  -> how sure it must be when tracking a face
        #                           across frames (helps smooth out jitter).
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=max_num_faces,
            refine_landmarks=True,  # gives extra detail around eyes/lips - useful for us!
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

    def process(self, frame):
        """
        Detects facial landmarks in the given frame.

        Args:
            frame (numpy.ndarray): A BGR image, e.g. from Camera.read_frame()

        Returns:
            list of (x, y, z) tuples in PIXEL coordinates if a face is found,
            otherwise None.
        """
        # MediaPipe expects RGB images, but OpenCV gives us BGR.
        # cv2 isn't imported here on purpose — we do the conversion manually
        # using simple slicing to avoid adding an unnecessary dependency line.
        # frame[:, :, ::-1] reverses the LAST axis (color channels): BGR -> RGB
        rgb_frame = frame[:, :, ::-1]

        # Run the model. This is the expensive, "real" computer vision step.
        results = self.face_mesh.process(rgb_frame)

        # If no face was found, MediaPipe gives us an empty/None result.
        if not results.multi_face_landmarks:
            return None

        # We only asked for 1 face (max_num_faces=1), so we take the first
        # (and only) detected face's landmarks.
        face_landmarks = results.multi_face_landmarks[0]

        # Convert MediaPipe's normalized (0.0-1.0) landmarks into pixel
        # coordinates, since that's far more useful to the rest of our app.
        frame_height, frame_width = frame.shape[:2]

        pixel_landmarks = []
        for landmark in face_landmarks.landmark:
            x_pixel = int(landmark.x * frame_width)
            y_pixel = int(landmark.y * frame_height)
            z_value = landmark.z  # depth - we keep this normalized, unused for now
            pixel_landmarks.append((x_pixel, y_pixel, z_value))

        return pixel_landmarks

    def close(self):
        """
        Releases MediaPipe's internal resources.
        Call this once when the program is shutting down.
        """
        self.face_mesh.close()