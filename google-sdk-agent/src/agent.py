class Agent:
    def __init__(self):
        self.is_running = False

    def start(self):
        if not self.is_running:
            self.is_running = True
            print("Agent started.")
        else:
            print("Agent is already running.")

    def stop(self):
        if self.is_running:
            self.is_running = False
            print("Agent stopped.")
        else:
            print("Agent is not running.")

    def execute_task(self, task):
        if self.is_running:
            print(f"Executing task: {task}")
            # Add task execution logic here
        else:
            print("Agent is not running. Please start the agent first.")