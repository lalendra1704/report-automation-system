from research_and_analyst.database.checkpoint import (
    get_checkpointer
)

from research_and_analyst.workflows.research_graph import (
    build_research_graph
)


def get_research_state(run_id):

    config = {
        "configurable": {
            "thread_id": run_id
        }
    }

    with get_checkpointer() as saver:

        graph = build_research_graph(saver)

        snapshot = graph.get_state(config)

        return snapshot.values