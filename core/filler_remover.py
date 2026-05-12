class FillerRemover:
    """
    Cleans voice commands by removing filler words and stuttering
    to improve matching accuracy for technical commands.
    """
    def __init__(self):
        # List of common English filler words and speech artifacts
        self.fillers = [
            "um", "uh", "err", "ah", "like", "you know", "actually", 
            "basically", "so", "well", "okay", "right", "you see",
            "just", "basically", "literally", "totally", "kind of", 
            "sort of", "maybe", "please", "could you", "i want to",
            "can you", "hey", "system", "engine"
        ]

    def clean(self, text):
        """
        Removes filler words and normalizes the command.
        """
        if not text:
            return ""
            
        words = text.lower().strip().split()
        cleaned_words = [w for w in words if w not in self.fillers]
        
        # Handle simple multi-word fillers like "you know"
        cleaned_text = " ".join(cleaned_words)
        for multi_filler in ["you know", "you see", "kind of", "sort of"]:
            cleaned_text = cleaned_text.replace(multi_filler, "")
            
        return cleaned_text.strip()

if __name__ == "__main__":
    remover = FillerRemover()
    test_text = "um so can you please like create for loop zero to n"
    print(f"Original: {test_text}")
    print(f"Cleaned:  {remover.clean(test_text)}")
