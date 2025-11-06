import unittest
from src.agent import Agent

class TestAgent(unittest.TestCase):

    def setUp(self):
        self.agent = Agent()

    def test_start(self):
        self.agent.start()
        self.assertTrue(self.agent.is_running)

    def test_stop(self):
        self.agent.start()
        self.agent.stop()
        self.assertFalse(self.agent.is_running)

    def test_execute_task(self):
        result = self.agent.execute_task("sample_task")
        self.assertEqual(result, "Task executed: sample_task")

if __name__ == '__main__':
    unittest.main()