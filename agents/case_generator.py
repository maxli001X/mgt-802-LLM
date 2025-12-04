class CaseGeneratorAgent:
    def __init__(self, model_client=None):
        self.model = model_client

    def generate_case(self, case_type='business'):
        # placeholder implementation
        return {
            'title': 'Sample Case',
            'prompt': 'Analyze the market and recommend a strategy.'
        }