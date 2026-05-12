import unittest
from core.context_predictor import ContextPredictor
from core.speculative_executor import SpeculativeExecutor
import asyncio

class TestEngineLogic(unittest.TestCase):
    def setUp(self):
        self.predictor = ContextPredictor()
        self.executor = SpeculativeExecutor()

    def test_prediction_flow(self):
        # Initial prediction should be empty or default
        next_cmds = self.predictor.predict_next("move forward")
        self.assertIn("stop", next_cmds)
        self.assertIn("turn left", next_cmds)

    def test_speculation_cancellation(self):
        async def run_test():
            await self.executor.speculate("test_cmd", lambda: asyncio.sleep(1))
            self.assertEqual(self.executor.active_speculation, "test_cmd")
            await self.executor.cancel()
            self.assertIsNone(self.executor.active_speculation)
        
        asyncio.run(run_test())

if __name__ == "__main__":
    unittest.main()
