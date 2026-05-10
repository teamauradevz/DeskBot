class VisionState:
    def __init__(self):
        self.frame = None
        self.timestamp = None
        self.camera_active = False

        # Face-related state
        self.faces = []
        self.face_count = 0
        self.face_present = False
