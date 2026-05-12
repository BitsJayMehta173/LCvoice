import os
import re
import json

class CodePatternAnalyzer:
    """
    Analyzes C++ source files to extract structural patterns and generate 
    voice commands and snippets for the Cognitive Reflex Engine.
    """
    def __init__(self):
        self.patterns = {}
        # Common structural regex patterns
        self.rules = [
            (r'for\s*\(\s*int\s+(\w+)\s*=\s*0\s*;\s*\1\s*<\s*(\w+)\.size\(\)\s*;\s*\+\+\1\s*\)', "iterate through {1}"),
            (r'for\s*\(\s*int\s+(\w+)\s*=\s*0\s*;\s*\1\s*<\s*(\w+)\s*;\s*\+\+\1\s*\)', "for loop from zero to {1}"),
            (r'vector\s*<\s*(\w+)\s*>\s+(\w+)\s*;', "declare vector of {0} named {1}"),
            (r'unordered_map\s*<\s*(\w+)\s*,\s*(\w+)\s*>\s+(\w+)\s*;', "declare hash map from {0} to {1}"),
            (r'if\s*\(\s*(\w+)\.count\((.*)\)\s*\)', "if key exists in {0}"),
            (r'return\s+\{(.*)\}\s*;', "return braced list"),
            (r'return\s+(\w+)\s*;', "return {0}"),
            (r'(\w+)\.push_back\((.*)\)\s*;', "push back to {0}"),
            (r'sort\((.*)\.begin\(\)\s*,\s*\1\.end\(\)\)\s*;', "sort the {0}"),
            (r'int\s+(\w+)\s*=\s*(.*)\s*;', "initialize integer {0}"),
        ]

    def analyze_file(self, filepath):
        if not os.path.exists(filepath):
            return
        
        with open(filepath, 'r') as f:
            lines = f.readlines()
            
        for line in lines:
            line = line.strip()
            for regex, template in self.rules:
                match = re.search(regex, line)
                if match:
                    # Fill template with captured groups
                    groups = match.groups()
                    command = template.format(*groups)
                    self.patterns[command] = line

    def analyze_directory(self, directory):
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.endswith(".cpp") or file.endswith(".h"):
                    self.analyze_file(os.path.join(root, file))

    def save_to_json(self, output_path):
        data = {
            "mode": "advanced_coding",
            "commands": list(self.patterns.keys()),
            "snippets": self.patterns
        }
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=4)
        print(f"Generated {len(self.patterns)} commands in {output_path}")

    def save_to_txt(self, output_path):
        with open(output_path, 'w') as f:
            f.write("# Generated Coding Commands\n\n")
            for cmd, code in self.patterns.items():
                f.write(f"Command: {cmd}\nCode:    {code}\n\n")
        print(f"Generated commands list in {output_path}")

if __name__ == "__main__":
    analyzer = CodePatternAnalyzer()
    # If the user has a directory of cpp files, they can run this:
    # analyzer.analyze_directory("./leetcode_repo")
    # analyzer.save_to_json("commands/advanced_coding.json")
    # analyzer.save_to_txt("ADVANCED_CODING_COMMANDS.txt")
    print("Pattern Analyzer initialized. Usage: analyzer.analyze_directory('path/to/cpp')")
