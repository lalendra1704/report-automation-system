from deepeval.models import DeepEvalBaseLLM

from research_and_analyst.config.llm import get_llm


class GroqEvaluator(DeepEvalBaseLLM):

    def __init__(self):
        self.model = get_llm()

    def load_model(self):
        return self.model

    def generate(self, prompt):
        return self.model.invoke(prompt).content

    async def a_generate(self, prompt):
        response = await self.model.ainvoke(prompt)
        return response.content

    def get_model_name(self):
        return self.model.model_name