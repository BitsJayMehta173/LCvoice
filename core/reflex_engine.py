import json
from vosk import Model, KaldiRecognizer

class ReflexEngine:
    """
    Ultra-fast keyword spotter for high-priority commands.
    Aims for <100ms latency by using a tiny vocabulary.
    """
    def __init__(self, model_path, sample_rate=16000):
        self.model = Model(model_path)
        # Narrow grammar to absolute minimum for speed
        reflex_grammar = '["stop", "emergency", "alert", "cancel", "help", "[unk]"]'
        self.recognizer = KaldiRecognizer(self.model, sample_rate, reflex_grammar)
        self.sample_rate = sample_rate

    def process_chunk(self, chunk):
        """
        Processes a single audio chunk and returns a command if detected.
        """
        if self.recognizer.AcceptWaveform(chunk):
            res = json.loads(self.recognizer.Result())
            text = res.get("text", "")
            if text and text != "[unk]":
                return text
        else:
            partial = json.loads(self.recognizer.PartialResult())
            text = partial.get("partial", "")
            if text and text != "[unk]":
                # Reflex triggers even on partials for these keywords!
                return text
        return None

if __name__ == "__main__":
    # This requires a vosk model in 'models/vosk-model-small-en-us-0.15'
    print("Reflex Engine initialized. (Needs model to run)")
