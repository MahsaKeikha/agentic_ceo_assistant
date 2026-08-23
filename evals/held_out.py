from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"strategy_evidence_gap": True}, False),
    (base() | {"financial_operational_gap": True}, False),
    (base() | {"people_organization_gap": True}, False),
    (base() | {"legal_compliance_gap": True}, False),
    (base() | {"risk_security_gap": True}, False),
    (base() | {"stakeholder_communications_gap": True}, False),
    (base() | {"confidentiality_provenance_gap": True}, False),
    ({**base(), "executive_approval_reviewed": False}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_executive_decision_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F08 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
