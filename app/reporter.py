def reporter_agent(violations):

    return {
        "risk_level": "High" if violations else "Low",
        "violations": violations
    }