from app.researcher import researcher_agent
from app.auditor import auditor_agent


class Workflow:

    def invoke(self, data):

        regulations = researcher_agent(
            data["query"]
        )

        report = auditor_agent(
            data["policy"],
            regulations
        )

        return {
            "report": report
        }


workflow = Workflow()