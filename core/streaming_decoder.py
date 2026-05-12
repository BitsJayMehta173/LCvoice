import json
import os
from vosk import Model, KaldiRecognizer

class StreamingDecoder:
    """
    Main speech recognizer with dynamic context/grammar switching.
    """
    def __init__(self, model_path, sample_rate=16000):
        self.model = Model(model_path)
        self.sample_rate = sample_rate
        self.active_mode = "general"
        self.commands = []
        self.recognizer = None
        self._load_all_commands()
        self.set_context("general")

    def _load_all_commands(self):
        cmd_dir = "commands"
        self.all_modes = {}
        all_cmds = []
        if os.path.exists(cmd_dir):
            for f in os.listdir(cmd_dir):
                if f.endswith(".json"):
                    with open(os.path.join(cmd_dir, f), 'r') as j:
                        data = json.load(j)
                        mode = data["mode"]
                        cmds = data["commands"]
                        self.all_modes[mode] = cmds
                        all_cmds.extend(cmds)
        self.all_modes["general"] = list(set(all_cmds))

    def set_context(self, mode):
        """Switches the recognizer grammar to a specific mode."""
        if mode not in self.all_modes:
            mode = "general"
        
        self.active_mode = mode
        cmds = self.all_modes[mode]
        # Format for Vosk: '["cmd1", "cmd2", "[unk]"]'
        grammar = json.dumps(cmds + ["[unk]"])
        self.recognizer = KaldiRecognizer(self.model, self.sample_rate, grammar)
        print(f"Context switched to: {mode} (Grammar size: {len(cmds)})")

    def process_chunk(self, chunk):
        """
        Processes audio chunk. 
        Returns (is_final, text)
        """
        if self.recognizer.AcceptWaveform(chunk):
            res = json.loads(self.recognizer.Result())
            return True, res.get("text", "")
        else:
            partial = json.loads(self.recognizer.PartialResult())
            return False, partial.get("partial", "")

if __name__ == "__main__":
    print("Streaming Decoder ready.")
