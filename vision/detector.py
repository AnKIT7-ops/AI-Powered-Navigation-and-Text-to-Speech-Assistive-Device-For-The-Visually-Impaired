"""
YOLOv8 (ultralytics) or Coral TPU tflite detector wrapper.
Auto-selects Coral if configured and available.
"""
import numpy as np
import cv2
import os

try:
    from tflite_runtime.interpreter import Interpreter  # for Coral/RPi
    CORAL_AVAILABLE = True
except Exception:
    CORAL_AVAILABLE = False

# Fallback to ultralytics if installed
try:
    from ultralytics import YOLO
    ULTRALYTICS_AVAILABLE = True
except Exception:
    ULTRALYTICS_AVAILABLE = False

class Detector:
    def __init__(self, cfg):
        self.model_path = cfg.get("path")
        self.use_coral = cfg.get("use_coral", False) and CORAL_AVAILABLE
        self.confidence_threshold = cfg.get("confidence_threshold", 0.7)  # 70% threshold
        if self.use_coral and self.model_path:
            self.interpreter = Interpreter(model_path=self.model_path)
            self.interpreter.allocate_tensors()
            self.mode = "tflite"
        elif ULTRALYTICS_AVAILABLE and self.model_path and os.path.exists(self.model_path):
            self.model = YOLO(self.model_path)
            self.mode = "yolo"
        else:
            self.mode = "none"
            print("Detector: No model available; detector will return empty list")

    def detect(self, frame):
        """
        Returns list of detections: [{"label": str, "score": float, "bbox": [x1,y1,x2,y2]}]
        Only returns detections above confidence threshold.
        """
        if self.mode == "yolo":
            results = self.model(frame)[0]
            dets = []
            if results.boxes is not None:
                for i in range(len(results.boxes)):
                    xyxy = results.boxes.xyxy[i].cpu().numpy()
                    conf = results.boxes.conf[i].cpu().numpy()
                    cls = results.boxes.cls[i].cpu().numpy()
                    
                    # Only include detections above confidence threshold
                    if conf >= self.confidence_threshold:
                        x1, y1, x2, y2 = map(int, xyxy)
                        dets.append({"label": self.model.names[int(cls)], "score": float(conf), "bbox": [x1, y1, x2, y2]})
            
            # Print detection details with confidence scores
            if dets:
                print(f"🔍 Detections (≥{self.confidence_threshold*100:.0f}%):")
                for det in dets:
                    print(f"   • {det['label']}: {det['score']*100:.1f}%")
            else:
                print(f"🔍 No detections above {self.confidence_threshold*100:.0f}% threshold")
                
            return dets
        elif self.mode == "tflite":
            # Minimal placeholder; implement interpreter preprocess/invoke/postprocess
            return []
        else:
            return []