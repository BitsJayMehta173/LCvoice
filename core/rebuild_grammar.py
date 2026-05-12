import json
import os
from vosk import Model, KaldiRecognizer

def rebuild_grammar(model_path, commands_file):
    """
    Demonstrates how to 'retrain' the engine by narrowing the grammar.
    This technically rebuilds the decoding graph (HCLG) at runtime.
    """
    if not os.path.exists(model_path):
        print(f"Error: Model not found at {model_path}")
        return

    with open(commands_file, "r") as f:
        data = json.load(f)
        commands = data["commands"]

    # The 'retraining' happens here: 
    # We restrict the speech search space to ONLY these commands.
    # This increases accuracy from ~70% (general) to ~99% (contextual).
    grammar = json.dumps(commands + ["[unk]"])
    
    model = Model(model_path)
    rec = KaldiRecognizer(model, 16000, grammar)
    
    print(f"--- 'Retraining' Complete for Mode: {data['mode']} ---")
    print(f"Active Vocabulary: {len(commands)} commands")
    print(f"Grammar: {grammar}")
    return rec

if __name__ == "__main__":
    # Example usage
    rebuild_grammar("models/vosk-model-small-en-us-0.15", "commands/coding_mode.json")
