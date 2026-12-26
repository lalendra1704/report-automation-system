AI Coding Assistant Prompt
Copilot / Amazon Q / किसी coding assistant को यह prompt दें:

Create the initial structure for a Python FastAPI research report generation project.

Requirements:
- Create a package named research_and_analyst.
- Create api/main.py.
- Initialize a FastAPI application with title "Research Report Generator".
- Add GET /health endpoint returning {"status": "ok"}.
- Create root main.py as the application entry point.
- Run the FastAPI app using uvicorn on 127.0.0.1 port 8000.
- Keep the implementation minimal.
- Do not add database, authentication, or business logic yet.
- Explain the generated folder structure and execution flow.

Prompt-writing pattern सीखिए
आगे almost हर AI coding prompt में:
WHAT
+
REQUIREMENTS
+
CONSTRAINTS
+
EXPECTED OUTPUT

WHAT:
Create FastAPI application

REQUIREMENTS:
health endpoint
uvicorn
package structure

CONSTRAINT:
Keep minimal
No database yet

OUTPUT:
Code + explanation

==================================================

AI Coding Assistant Prompt
Copilot / Amazon Q को:

Implement a research request API in my existing FastAPI project.

Requirements:

1. Create a Pydantic model named ResearchRequest.
2. Fields:
   - topic: string, minimum 3 and maximum 500 characters
   - mode: quick, standard, or deep; default standard
   - instructions: optional string with empty string default

3. Create an APIRouter with prefix /api/v1.

4. Add:
   POST /research

5. The endpoint should accept ResearchRequest and temporarily return:
   topic, mode, instructions, and status="pending".

6. Register the router in the existing FastAPI application.

Keep models and routes in separate modules.

Do not add database, LangGraph, authentication, or background workers yet.

After generating the code, explain:
- request validation flow
- why Pydantic is used
- why APIRouter is separated from main.py

Prompt pattern
Notice:
Context
   +
Exact Requirements
   +
Folder/Architecture
   +
What NOT to build
   +
Explain generated code

======================
Langgraph prompt:
Create a basic LangGraph workflow for my existing research report system.

Requirements:
- Use TypedDict for ResearchState.
- State fields: topic, plan, findings, final_report.
- Create three nodes:
  1. plan_research
  2. research
  3. write_report
- Flow:
  START -> plan_research -> research -> write_report -> END
- Each node should read from state and return only its state updates.
- Create build_research_graph() that compiles and returns the graph.
- Do not add an LLM, web search, agents, conditional routing, or persistence yet.
- Explain State, Node, Edge, and compile().


AI coding assistant prompt
Copilot/Amazon Q को आप यह दे सकते हो:
Integrate Groq into my existing LangGraph research workflow.

Requirements:
- Use langchain-groq ChatGroq.
- Load GROQ_API_KEY from .env.
- Do not hardcode secrets.
- Keep LLM creation in config/llm.py.
- Update the existing nodes:
  plan_research
  research
  write_report
- Each node should call the Groq LLM and return only its LangGraph state update.
- Use temperature=0.
- Do not change the existing graph topology.
- Do not add web search or RAG yet.
- Explain the LLM invocation flow.

==========

AI-assistant prompt
Add Tavily web search to my existing LangGraph research workflow.

Requirements:
- Use langchain-tavily.
- Read TAVILY_API_KEY from environment.
- Create research/tools.py.
- Add evidence to ResearchState.
- Create a search_web node.
- Search using the research topic and plan.
- Pass retrieved evidence to the research node.
- The Groq LLM must analyze only retrieved evidence.
- Keep my existing Groq configuration unchanged.
- Do not implement multi-agent architecture yet.