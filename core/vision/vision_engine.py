import time
import cv2

from core.vision.face.face_detector import FaceDetector
from core.vision.camera.camera_manager import CameraManager
from core.vision.vision_state import VisionState


class VisionEngine:
    def __init__(self, fps=10, debug=True):
        self.fps = fps
        self.frame_interval = 1.0 / fps
        self.debug = debug

        self.camera = CameraManager()
        self.state = VisionState()
        self.running = False
        self.face_detector = FaceDetector(
            cascade_path="models/vision/haarcascade_frontalface_default.xml"
        )


    def start(self):
        self.camera.open()
        self.running = True
        self.state.camera_active = True

        print("👁️ Vision Engine started")

        while self.running:
            start_time = time.time()

            frame = self.camera.read_frame()
            if frame is None:
                continue

            # Face detection
            faces = self.face_detector.detect_faces(frame)

            # Update state
            self.state.frame = frame
            self.state.timestamp = start_time
            self.state.faces = faces
            self.state.face_count = len(faces)
            self.state.face_present = len(faces) > 0


            # Debug view
            if self.debug:
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

                cv2.putText(
                    frame,
                    f"Faces: {len(faces)}",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

                cv2.imshow("AURA Vision", frame)

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    self.stop()

            # FPS control
            elapsed = time.time() - start_time
            sleep_time = self.frame_interval - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)

        self.shutdown()

    def stop(self):
        print("👁️ Vision Engine stopping")
        self.running = False

    def shutdown(self):
        self.camera.release()
        self.state.camera_active = False
        cv2.destroyAllWindows()
        print("👁️ Vision Engine stopped cleanly")
