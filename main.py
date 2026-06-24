"""
main.py

Entry point for EyePause.

CURRENT STAGE: Phase 7 - Video Playback Integration.
We now send real play/pause commands to whatever video player has
focus, in addition to displaying and logging the pause state.
"""

import cv2
import config
from vision.camera import Camera
from vision.face_mesh_detector import FaceMeshDetector
from vision.eye_extractor import extract_eyes
from logic.eye_openness import calculate_average_ear
from logic.pause_state import PauseState
from output.logger import EventLogger
from output.playback_controller import PlaybackController
from output import display


def main():
    camera = Camera()
    detector = FaceMeshDetector()
    pause_state = PauseState(pause_trigger_seconds=config.PAUSE_TRIGGER_SECONDS)
    logger = EventLogger(log_file_path="eyepause.log")
    playback = PlaybackController()

    was_paused = False

    print("EyePause ready. Press 'q' to quit.")
    logger.log("EyePause started.")

    try:
        while True:
            frame = camera.read_frame()
            landmarks = detector.process(frame)

            eyes = None
            ear_value = None

            if landmarks is not None:
                eyes = extract_eyes(landmarks)
                ear_value = calculate_average_ear(eyes["left"], eyes["right"])
                eyes_closed = ear_value < config.EYE_CLOSED_THRESHOLD
                pause_state.update(eyes_closed)

                if pause_state.is_paused and not was_paused:
                    logger.log("PAUSE triggered (eyes closed too long).")
                elif not pause_state.is_paused and was_paused:
                    logger.log("Resumed (eyes opened).")

                was_paused = pause_state.is_paused

                # NEW: tell the playback controller what SHOULD be
                # happening right now. It decides whether a toggle
                # keypress is actually needed.
                should_be_playing = not pause_state.is_paused
                playback.update(should_be_playing)

            display.render_frame(frame, landmarks, eyes, ear_value, pause_state)
            cv2.imshow(config.WINDOW_NAME, frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord(config.QUIT_KEY):
                logger.log("Quit key pressed. Shutting down.")
                break

    finally:
        camera.release()
        detector.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()