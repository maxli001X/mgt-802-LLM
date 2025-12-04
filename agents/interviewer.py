class InterviewerAgent:
    def __init__(self, model_client=None):
        self.model = model_client

    def next_question(self, session_state):
        return "Can you walk me through your approach?"