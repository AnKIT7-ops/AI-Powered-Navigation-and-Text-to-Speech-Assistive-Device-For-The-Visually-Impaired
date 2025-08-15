# Conversational Scene Description Glasses (Offline)

This repo contains an offline-capable starter implementation for:

- Object detection (YOLOv8 or Coral TPU)
- OCR (Tesseract/PaddleOCR)
- Local LLM (ggml via llama-cpp-python)
- Offline ASR (VOSK)
- Offline TTS (Coqui TTS)

See config.py for model paths. On Raspberry Pi + Coral, use tflite models for detection.
