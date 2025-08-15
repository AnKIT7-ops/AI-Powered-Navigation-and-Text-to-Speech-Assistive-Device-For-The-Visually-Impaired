import cv2

class Camera:
    def __init__(self, cfg):
        self.src = cfg.get("src", 0)
        self.width = cfg.get("width", 640)
        self.height = cfg.get("height", 480)
        self.cap = cv2.VideoCapture(self.src)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)

    def read_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            raise RuntimeError("Camera read failed")
        # convert BGR->RGB if needed downstream
        return frame

    def close(self):
        if self.cap:
            self.cap.release()