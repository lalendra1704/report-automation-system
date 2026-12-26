from langgraph.types import Command
from research_and_analyst.workflows.research_graph import (
    build_research_graph
)

graph = build_research_graph()

config = {
    "configurable": {
        "thread_id": "research-001"
    }
}

result = graph.invoke({
    "topic": "Impact of Generative AI on Digital Marketing",
    "plan": "",
    "analysts": [],
    "approved": False,
    "analyst_results": [],
    "final_report": "",

    # NEW — Critic Agent fields
    "research_gaps": [],
    "research_sufficient": False,
    "iteration": 0,

    "evidence_sources": [],
    "verified_claims": [],
    "rejected_claims": [],

    "evaluation": {},
    "quality_score": 0.0,
    "revision_count": 0,
    "revision_feedback": [],
    "quality_passed": False,

}, config=config)


while result.get("__interrupt__"):

    print("\n========== ANALYST APPROVAL ==========")

    for analyst in result["analysts"]:
        print(f"\nName: {analyst['name']}")
        print(f"Role: {analyst['role']}")
        print(f"Focus: {analyst['focus']}")

    choice = input("\nApprove analysts? (yes/no): ")

    approved = choice.strip().lower() == "yes"

    result = graph.invoke(
        Command(resume=approved),
        config=config
    )


# NEW — Critic Review Output
print("\n========== CRITIC REVIEW ==========")

print("Research rounds:", result["iteration"])
print("Sufficient:", result["research_sufficient"])
print("Remaining gaps:", result["research_gaps"])

print("\n========== FACT CHECK REVIEW ==========")

print("Verified claims:", len(result["verified_claims"]))

print("Rejected claims:", len(result["rejected_claims"]))

for claim in result["verified_claims"]:

    print("\nClaim:", claim["claim"])
    print("Status:", claim["status"])
    print("Sources:", claim["sources"])

print("\n========== REPORT EVALUATION ==========")

for metric, value in result["evaluation"].items():
    print(f"{metric}: {value}")

print("Quality Score:", result["quality_score"])

print("Total Revisions:", result["revision_count"])

print("Quality Passed:", result["quality_passed"])

if not result["quality_passed"]:
    print("WARNING: Report did not meet quality criteria.")


print("\n========== FINAL REPORT ==========")
print(result["final_report"])