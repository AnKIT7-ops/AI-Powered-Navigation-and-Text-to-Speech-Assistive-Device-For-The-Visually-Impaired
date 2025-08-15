"""
VOSK-based offline ASR wrapper with a short-listen helper.
"""
import os
import queue, sounddevice as sd, json
from vosk import Model, KaldiRecognizer

class ASR:
    def __init__(self, cfg):
        model_path = cfg.get("path")
        self.q = queue.Queue()
        self.samplerate = 16000
        if model_path and os.path.exists(model_path):
            try:
                self.model = Model(model_path)
                self.rec = KaldiRecognizer(self.model, self.samplerate)
            except Exception as e:
                print(f"ASR: Failed to load model {model_path}: {e}")
                self.model = None
                self.rec = None
        else:
            print(f"ASR: Model path not found: {model_path}")
            self.model = None
            self.rec = None

    def _callback(self, indata, frames, time, status):
        if status:
            print("ASR status:", status)
        self.q.put(bytes(indata))

    def listen_short(self, timeout=3.0):
        if not self.rec:
            print("ASR: Voice recognition not available")
            return None
        
        try:
            with sd.RawInputStream(samplerate=self.samplerate, blocksize=8000, dtype='int16',
                                  channels=1, callback=self._callback):
                text = ""
                import time as _t
                endtime = _t.time() + timeout
                while _t.time() < endtime:
                    try:
                        data = self.q.get(timeout=0.5)
                    except queue.Empty:
                        continue
                    if self.rec.AcceptWaveform(data):
                        res = json.loads(self.rec.Result())
                        text = res.get("text", "")
                        if text:
                            return text
                # final partial
                try:
                    res = json.loads(self.rec.FinalResult())
                    return res.get("text", "")
                except:
                    return text or None
        except Exception as e:
            print(f"ASR: Error during listening: {e}")
            return None