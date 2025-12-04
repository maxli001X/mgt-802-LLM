class CoachAgent:
    def __init__(self, model_client=None):
        self.model = model_client

    def generate_feedback(self, evaluation):
        return ['Work on structuring answers', 'Practice mental math']