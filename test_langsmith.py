from dotenv import load_dotenv

load_dotenv()

from research_and_analyst.config.llm import get_llm

llm = get_llm()

response = llm.invoke("Explain Agentic AI in one sentence.")

print(response.content)