import cv2

class OCR:
    def __init__(self, cfg):
        self.engine = cfg.get("engine", "tesseract")
        # Check if tesseract is available
        try:
            import pytesseract
            self.pytesseract = pytesseract
            self.available = True
        except ImportError:
            print("OCR: pytesseract not available")
            self.available = False
        except Exception as e:
            print(f"OCR: Tesseract not available: {e}")
            self.available = False

    def extract_text(self, frame):
        if not self.available:
            return {"raw_text": ""}
        try:
            # Convert to grayscale and run pytesseract for simplicity
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            text = self.pytesseract.image_to_string(gray)
            return {"raw_text": text.strip()}
        except Exception as e:
            print(f"OCR: Error extracting text: {e}")
            return {"raw_text": ""}