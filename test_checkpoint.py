from langgraph.types import Command

from research_and_analyst.database.checkpoint import (
    get_checkpointer
)

from research_and_analyst.workflows.research_graph import (
    build_research_graph
)


config = {
    "configurable": {
        "thread_id": "persistent-research-001"
    }
}


with get_checkpointer() as saver:

    graph = build_research_graph(saver)

    snapshot = graph.get_state(config)

    if not snapshot.values:

        print("Starting new research session")

        result = graph.invoke({
            "topic": "Impact of AI on Digital Marketing",
            "plan": "",
            "analysts": [],
            "approved": False,
            "analyst_results": [],
            "final_report": "",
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
            "quality_passed": False
        }, config=config)

        print("Checkpoint saved.")

    elif any(
        task.interrupts for task in snapshot.tasks
    ):

        print("Interrupted session found.")

        for analyst in snapshot.values["analysts"]:
            print(analyst["name"])

        choice = input("Approve analysts? (yes/no): ")

        result = graph.invoke(
            Command(
                resume=choice.strip().lower() == "yes"
            ),
            config=config
        )

    elif snapshot.next:

        print("Recovering unfinished workflow.")

        result = graph.invoke(None, config=config)

    else:

        print("Session already completed.")

        result = snapshot.values

    print("\nNext nodes:", graph.get_state(config).next)

    print("\nFinal Report:")
    print(result.get("final_report", ""))