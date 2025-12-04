class EvaluatorAgent:
    def __init__(self, model_client=None):
        self.model = model_client

    def evaluate_transcript(self, transcript):
        return {'score': 0, 'notes': 'Placeholder evaluation'}