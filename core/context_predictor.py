import json
import os

class ContextPredictor:
    """
    Learns and predicts command sequences to narrow vocabulary.
    Uses a transition graph defined in command JSONs.
    """
    def __init__(self, commands_dir="commands"):
        self.transitions = {}
        self.history = []
        self._load_transitions(commands_dir)

    def _load_transitions(self, directory):
        if not os.path.exists(directory):
            return
        for f in os.listdir(directory):
            if f.endswith(".json"):
                with open(os.path.join(directory, f), 'r') as j:
                    data = json.load(j)
                    # Merge transitions
                    self.transitions.update(data.get("transitions", {}))

    def predict_next(self, current_command):
        """Returns a list of likely next commands."""
        self.history.append(current_command)
        if len(self.history) > 10:
            self.history.pop(0)
            
        return self.transitions.get(current_command, [])

    def get_context_for_command(self, command):
        """Finds which mode a command belongs to."""
        # This could be more sophisticated
        pass

if __name__ == "__main__":
    predictor = ContextPredictor()
    print("Context Predictor initialized.")
    print(f"Predictions for 'move forward': {predictor.predict_next('move forward')}")
