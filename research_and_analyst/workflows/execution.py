from langgraph.types import Command

from research_and_analyst.database.checkpoint import (
    get_checkpointer
)

from research_and_analyst.workflows.research_graph import (
    build_research_graph
)

from research_and_analyst.workflows.initial_state import (
    create_initial_state
)


def execute_research(run, job):

    config = {
        "configurable": {
            "thread_id": run.id
        }
    }

    with get_checkpointer() as saver:

        graph = build_research_graph(saver)

        if job.action == "start":

            result = graph.invoke(
                create_initial_state(run.topic),
                config=config
            )

        elif job.action == "resume":

            result = graph.invoke(
                Command(resume=job.approved),
                config=config
            )

        else:
            raise ValueError("Invalid job action")

        snapshot = graph.get_state(config)

        if any(task.interrupts for task in snapshot.tasks):

            return "awaiting_approval"

        if snapshot.next:
            raise RuntimeError("Workflow is unfinished")

        return "completed"