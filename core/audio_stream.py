import sounddevice as sd
import numpy as np
import webrtcvad
import queue
import threading
import time

class AudioStream:
    def __init__(self, sample_rate=16000, frame_duration_ms=30, vad_aggressiveness=3):
        self.sample_rate = sample_rate
        self.frame_duration_ms = frame_duration_ms
        self.frame_size = int(sample_rate * frame_duration_ms / 1000)
        try:
            import webrtcvad
            self.vad = webrtcvad.Vad(vad_aggressiveness)
            self.use_fallback_vad = False
        except ImportError:
            print("[WARNING] webrtcvad not found. Falling back to energy-based VAD.")
            self.use_fallback_vad = True
            self.energy_threshold = 500 # Adjust based on mic sensitivity
        self.audio_queue = queue.Queue()
        self.is_running = False
        self._thread = None

    def _callback(self, indata, frames, time_info, status):
        if status:
            print(f"Audio Status: {status}")
        # Convert to 16-bit PCM for VAD/Vosk
        pcm_data = (indata * 32767).astype(np.int16).tobytes()
        self.audio_queue.put(pcm_data)

    def start(self):
        self.is_running = True
        self._stream = sd.InputStream(
            samplerate=self.sample_rate,
            channels=1,
            dtype='float32',
            blocksize=self.frame_size,
            callback=self._callback
        )
        self._stream.start()

    def stop(self):
        self.is_running = False
        if hasattr(self, '_stream'):
            self._stream.stop()
            self._stream.close()

    def get_chunks(self):
        """Yields audio chunks as they arrive."""
        while self.is_running:
            try:
                chunk = self.audio_queue.get(timeout=1.0)
                yield chunk
            except queue.Empty:
                continue

    def get_vad_chunks(self):
        """Yields only chunks where speech is detected."""
        for chunk in self.get_chunks():
            if not self.use_fallback_vad:
                if self.vad.is_speech(chunk, self.sample_rate):
                    yield chunk
            else:
                # Fallback: Simple RMS Energy detection
                audio_data = np.frombuffer(chunk, dtype=np.int16)
                rms = np.sqrt(np.mean(audio_data.astype(np.float32)**2))
                if rms > self.energy_threshold:
                    yield chunk

if __name__ == "__main__":
    # Test tool
    stream = AudioStream()
    print("Starting stream... Speak into the mic.")
    stream.start()
    try:
        for i, chunk in enumerate(stream.get_vad_chunks()):
            print(f"Speech detected! Chunk {i}", end='\r')
    except KeyboardInterrupt:
        stream.stop()
        print("\nStopped.")
