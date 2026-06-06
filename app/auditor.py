def auditor_agent(policy_text, regulations):

    violations = []

    if "KYC" not in policy_text:
        violations.append("Missing KYC verification")

    if "report" not in policy_text.lower():
        violations.append("Transaction reporting policy missing")

    return violations