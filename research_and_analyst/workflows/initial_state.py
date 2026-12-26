def create_initial_state(topic):

    return {
        "topic": topic,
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
    }