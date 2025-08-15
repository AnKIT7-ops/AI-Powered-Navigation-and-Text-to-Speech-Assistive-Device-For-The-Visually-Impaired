"""
Simple TTS wrapper using Windows SAPI for reliable speech synthesis.
"""
import subprocess
import threading
import time

class TTS:
    def __init__(self, cfg):
        self.available = True
        self.last_speak_time = 0
        self.min_interval = 1.0  # Minimum seconds between speech outputs
        print("TTS initialized with Windows SAPI")

    def speak(self, text):
        if not text or not self.available:
            return
        
        # Prevent too frequent speech output
        current_time = time.time()
        if current_time - self.last_speak_time < self.min_interval:
            return
        
        try:
            # Print the text for debugging
            print(f"TTS Speaking: {text}")
            
            # Use Windows PowerShell to speak the text
            def speak_thread():
                try:
                    # Use a simpler PowerShell command
                    ps_command = f'[System.Speech.Synthesis.SpeechSynthesizer]::new().Speak("{text}")'
                    subprocess.run(['powershell', '-Command', ps_command], 
                                 capture_output=True, timeout=3)
                except Exception as e:
                    print(f"TTS speak error: {e}")
            
            # Start speaking in background thread
            thread = threading.Thread(target=speak_thread)
            thread.daemon = True
            thread.start()
            
            self.last_speak_time = current_time
            
        except Exception as e:
            print(f"TTS speak error: {e}")