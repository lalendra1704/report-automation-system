from pathlib import Path
from langgraph.checkpoint.sqlite import SqliteSaver


def get_checkpointer():

    Path("data").mkdir(exist_ok=True)

    return SqliteSaver.from_conn_string(
        "data/checkpoints.db"
    )