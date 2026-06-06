from researcher import researcher_agent
from auditor import auditor_agent
from reporter import reporter_agent

query = "KYC regulations"

policy = """
Our bank allows customer onboarding.
"""

# Get regulations
regulations = researcher_agent(query)

# Audit policy
violations = auditor_agent(policy, regulations)

# Generate report
report = reporter_agent(violations)

print("\nCompliance Report:\n")
print(report)