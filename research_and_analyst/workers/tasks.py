from threading import Thread, Event
from sqlalchemy import select

from research_and_analyst.database.db import SessionLocal
from research_and_analyst.database.models import ResearchJob, ResearchRun
from research_and_analyst.workflows.execution import execute_research
from research_and_analyst.logger.logging_config import get_logger

logger = get_logger(__name__)


class BackgroundResearch:

    def __init__(self):
        self.wake = Event()
        self.stop_event = Event()

        self.thread = Thread(
            target=self.run,
            daemon=True
        )

    def start(self):
        self.thread.start()
        logger.info("Background worker started")

    def dispatch(self):
        self.wake.set()
        logger.info("Research job dispatched")

    def stop(self):
        self.stop_event.set()
        self.wake.set()
        self.thread.join()

        logger.info("Background worker stopped")

    def run(self):

        while not self.stop_event.is_set():

            self.wake.clear()

            with SessionLocal() as db:

                job = db.scalar(
                    select(ResearchJob).where(
                        ResearchJob.status == "pending"
                    )
                )

                if job:

                    run = db.get(ResearchRun, job.run_id)

                    if run is None:
                        logger.warning(
                            f"Research run not found: {job.run_id}"
                        )

                        job.status = "failed"
                        db.commit()
                        continue

                    try:

                        job.status = "running"
                        run.status = "running"

                        db.commit()

                        logger.info(
                            f"Executing research: {run.id}"
                        )

                        status = execute_research(run, job)

                        job.status = "completed"
                        run.status = status

                        db.commit()

                        logger.info(
                            f"Research {run.id} status: {status}"
                        )

                    except Exception:

                        logger.exception(
                            f"Research execution failed: {run.id}"
                        )

                        db.rollback()

                        job.status = "failed"
                        run.status = "failed"

                        db.commit()

                    continue

            self.wake.wait(timeout=1)