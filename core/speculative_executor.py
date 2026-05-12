import asyncio

class SpeculativeExecutor:
    """
    Handles speculative execution of commands.
    Allows 'preparing' an action before confirmation.
    """
    def __init__(self):
        self.active_speculation = None
        self.current_task = None
        self.snippets = {}
        self._load_snippets()

    def _load_snippets(self):
        import json
        import os
        cmd_dir = "commands"
        self.snippets = {}
        if os.path.exists(cmd_dir):
            for f in os.listdir(cmd_dir):
                if f.endswith(".json"):
                    with open(os.path.join(cmd_dir, f), "r") as j:
                        data = json.load(j)
                        # Store keys in lowercase for robust matching
                        for k, v in data.get("snippets", {}).items():
                            self.snippets[k.lower().strip()] = v
        print(f"[DEBUG] Loaded {len(self.snippets)} snippets.")

    async def speculate(self, command_name, prepare_func):
        """
        Starts a speculative task. Cancels any previous speculation.
        """
        if self.active_speculation == command_name:
            return # Already speculating this
            
        await self.cancel()
        
        self.active_speculation = command_name
        print(f"[SPECULATION] Preparing: {command_name}")
        self.current_task = asyncio.create_task(prepare_func())

    async def commit(self, command_name, execute_func):
        """
        Finalizes an execution.
        """
        if self.active_speculation == command_name:
            print(f"[COMMIT] Executing: {command_name}")
            await execute_func()
            self.active_speculation = None
            self.current_task = None
        else:
            # We weren't speculating or were speculating something else
            await self.cancel()
            await execute_func()

    async def cancel(self):
        """Cancels current speculative task."""
        if self.current_task:
            print(f"[CANCEL] Aborting speculation: {self.active_speculation}")
            self.current_task.cancel()
            try:
                await self.current_task
            except asyncio.CancelledError:
                pass
        self.active_speculation = None
        self.current_task = None

async def dummy_prepare():
    print("  ... Speculative prep (warming up engines) ...")
    await asyncio.sleep(2)
    print("  ... Prep complete.")

async def dummy_execute():
    print("  !!! EXECUTION CONFIRMED !!!")

if __name__ == "__main__":
    # Test logic
    executor = SpeculativeExecutor()
    asyncio.run(executor.speculate("test", dummy_prepare))
