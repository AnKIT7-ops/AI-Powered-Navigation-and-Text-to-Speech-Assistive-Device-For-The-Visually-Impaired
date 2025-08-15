# small helpers for audio I/O (placeholder)
def play_wav(path):
    import sounddevice as sd, soundfile as sf
    data, sr = sf.read(path, dtype='float32')
    sd.play(data, sr)
    sd.wait()