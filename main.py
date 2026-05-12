import os
import sys
import asyncio
import json
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.layout import Layout
from rich.table import Table
from rich.progress import BarColumn, Progress

# Import core components
from core.audio_stream import AudioStream
from core.reflex_engine import ReflexEngine
from core.streaming_decoder import StreamingDecoder
from core.context_predictor import ContextPredictor
from core.speculative_executor import SpeculativeExecutor

console = Console()

class CognitiveReflexEngine:
    def __init__(self, model_path):
        self.audio = AudioStream()
        self.reflex = ReflexEngine(model_path)
        self.decoder = StreamingDecoder(model_path)
        self.predictor = ContextPredictor()
        self.executor = SpeculativeExecutor()
        
        self.current_partial = ""
        self.last_final = ""
        self.last_code = ""
        self.active_speculation = "None"
        self.confidence = 0
        self.mode = "general"
        
    def create_layout(self):
        layout = Layout()
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="main", ratio=1),
            Layout(name="footer", size=3)
        )
        layout["main"].split_row(
            Layout(name="left", ratio=2),
            Layout(name="right", ratio=1)
        )
        return layout

    def get_dashboard(self):
        table = Table(show_header=False, expand=True)
        table.add_row("[bold cyan]Mode:[/]", f"[yellow]{self.mode}[/]")
        table.add_row("[bold green]Partial:[/]", f"[white]{self.current_partial}[/]")
        table.add_row("[bold magenta]Speculating:[/]", f"[bold red]{self.active_speculation}[/]")
        table.add_row("[bold blue]Confidence:[/]", f"{self.confidence}%")
        table.add_row("[bold green]Last Cmd:[/]", f"[white]{self.last_final}[/]")
        table.add_row("[bold yellow]Code Output:[/]", f"[bold green]{self.last_code}[/]")
        
        hist_panel = Panel(table, title="[bold]Cognitive Reflex Engine[/]", border_style="bright_blue")
        return hist_panel

    async def dummy_prep(self, cmd):
        await asyncio.sleep(0.5)
        self.active_speculation = cmd

    async def dummy_exec(self, cmd):
        self.last_final = cmd
        cmd_clean = cmd.lower().strip()
        
        # 1. Try exact match
        code = self.executor.snippets.get(cmd_clean)
        
        # 2. Try partial match if exact fails
        if not code:
            for key, val in self.executor.snippets.items():
                if cmd_clean in key or key in cmd_clean:
                    code = val
                    break
                    
        self.last_code = code if code else "/* No Snippet Found */"
        self.active_speculation = "COMPLETED"
        # In a real app, this would trigger the actual hardware/API call
        
    async def run(self):
        self.audio.start()
        layout = self.create_layout()
        
        with Live(self.get_dashboard(), refresh_per_second=10) as live:
            for chunk in self.audio.get_chunks():
                # 1. Reflex Check (High Priority)
                reflex_cmd = self.reflex.process_chunk(chunk)
                if reflex_cmd:
                    self.active_speculation = f"REFLEX: {reflex_cmd.upper()}"
                    await self.executor.cancel()
                    # Immediate reflex execution
                    continue

                # 2. Main Decoder
                is_final, text = self.decoder.process_chunk(chunk)
                
                if text:
                    if is_final:
                        self.current_partial = ""
                        self.confidence = 100
                        await self.executor.commit(text, lambda: self.dummy_exec(text))
                        
                        # Context prediction for next time
                        next_cmds = self.predictor.predict_next(text)
                        # Could dynamically narrow grammar here...
                    else:
                        self.current_partial = text
                        # Heuristic confidence based on word length and matches
                        self.confidence = min(len(text) * 15, 95)
                        
                        if self.confidence > 70:
                            await self.executor.speculate(text, lambda: self.dummy_prep(text))
                            self.active_speculation = text
                
                live.update(self.get_dashboard())

if __name__ == "__main__":
    # Check for model
    model_path = "models/vosk-model-small-en-us-0.15"
    if not os.path.exists(model_path):
        console.print(f"[bold red]Error:[/] Model not found at {model_path}")
        console.print("Please download it from https://alphacephei.com/vosk/models and extract it.")
        sys.exit(1)

    engine = CognitiveReflexEngine(model_path)
    try:
        asyncio.run(engine.run())
    except KeyboardInterrupt:
        engine.audio.stop()
