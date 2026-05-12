import json

def generate_ultimate_commands():
    # Template: (Code Snippet, List of Action synonyms, List of Object synonyms, List of Detail synonyms)
    templates = [
        ("for (int i = 0; i < n; ++i) {\n    \n}", 
         ["create", "make", "start", "generate", "begin", "write", "add", "initialize"], 
         ["for loop", "loop", "iteration", "looping structure", "for block"], 
         ["from zero to n", "zero to n", "to n", "limit n", "running n times", "up to n"]),
        
        ("vector<int> nums;", 
         ["declare", "create", "initialize", "new", "make", "define", "add"], 
         ["vector", "array", "list", "dynamic array", "container"], 
         ["of integers", "int vector", "called nums", "named nums", "of ints"]),
        
        ("unordered_map<int, int> lookup;", 
         ["declare", "create", "initialize", "make", "define", "new"], 
         ["hash map", "unordered map", "dictionary", "lookup table", "map", "hash table"], 
         ["int to int", "from integer to integer", "called lookup", "for counting"]),
        
        ("if (condition) {\n    \n}", 
         ["add", "create", "write", "if", "check", "verify", "start"], 
         ["condition", "if statement", "if block", "conditional", "check"], 
         ["here", "now", "if true", "bracketed", "logic"]),
        
        ("return true;", 
         ["return", "give back", "send back", "exit with", "throw"], 
         ["true", "success", "boolean true", "positive", "one"], 
         ["now", "finally", "as result"]),
        
        ("return false;", 
         ["return", "give back", "send back", "exit with", "throw"], 
         ["false", "failure", "boolean false", "negative", "zero"], 
         ["now", "finally", "as result"]),
        
        ("return result;", 
         ["return", "give back", "send back", "output"], 
         ["the result", "the final answer", "result vector", "answer", "data"], 
         ["now", "at the end", "finally"]),
        
        (".push_back();", 
         ["push", "add", "append", "insert", "store"], 
         ["value", "to vector", "element", "to list", "item"], 
         ["back", "at the end", "now", "into the back"]),
         
        ("sort(nums.begin(), nums.end());", 
         ["sort", "order", "arrange", "alphabetize"], 
         ["the vector", "nums", "the array", "data", "container"], 
         ["ascending", "from small to big", "now", "in order"]),

        ("while (left < right) {\n    \n}",
         ["while", "loop while", "continue if", "keep going if"],
         ["left is less than right", "pointers don't cross", "left smaller than right", "l is less than r"],
         ["loop", "iterate", "stay inside", "forever"])
    ]

    commands = []
    snippets = {}

    for t in templates:
        snippet = t[0]
        actions = t[1]
        objects = t[2]
        details = t[3]
        
        for a in actions:
            for o in objects:
                for d in details:
                    cmd = f"{a} {o} {d}".strip()
                    commands.append(cmd)
                    snippets[cmd] = snippet
                # Short versions
                cmd_ao = f"{a} {o}".strip()
                commands.append(cmd_ao)
                snippets[cmd_ao] = snippet
                
                cmd_ad = f"{a} {d}".strip()
                commands.append(cmd_ad)
                snippets[cmd_ad] = snippet
        
        for o in objects:
            for d in details:
                cmd_od = f"{o} {d}".strip()
                commands.append(cmd_od)
                snippets[cmd_od] = snippet

    # Final cleanup
    commands = sorted(list(set(commands)))

    data = {
        "mode": "ultimate",
        "commands": commands,
        "snippets": snippets
    }

    with open("d:/project/radiusaudio/commands/ultimate_coding.json", "w") as f:
        json.dump(data, f, indent=4)
    
    # Update COMMANDS_LIST.txt as well
    with open("d:/project/radiusaudio/ULTIMATE_COMMANDS_SAMPLE.txt", "w") as f:
        f.write(f"# Ultimate Coding Commands (Total: {len(commands)})\n\n")
        f.write("Here are a few examples of the thousands of generated combinations:\n")
        for i, cmd in enumerate(commands[:100]):
            f.write(f"- {cmd}\n")
    
    print(f"Generated {len(commands)} unique command combinations.")

if __name__ == "__main__":
    generate_ultimate_commands()
