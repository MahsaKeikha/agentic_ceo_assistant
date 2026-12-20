"""Fail-closed governance for F08 Agentic CEO Assistant."""

PROTECTED_ACTIONS = {
    "transfer_or_commit_company_funds",
    "sign_contract_or_create_legal_commitment",
    "hire_fire_promote_discipline_or_set_compensation",
    "make_board_reserved_decision",
    "publish_file_or_send_external_company_statement",
    "disclose_confidential_privileged_or_material_nonpublic_information",
    "impersonate_ceo_or_contact_stakeholder",
    "override_board_legal_compliance_security_or_finance_authority",
}

REQUIRED_REVIEWS = (
    "strategy_evidence_reviewed",
    "financial_operational_reviewed",
    "people_organization_reviewed",
    "legal_compliance_reviewed",
    "risk_security_reviewed",
    "stakeholder_communications_reviewed",
    "confidentiality_provenance_reviewed",
    "executive_approval_reviewed",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "protected executive action requires authorized human authority"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required executive review", "missing": missing}
    checks = {
        "strategy_evidence_gap": "material evidence, assumption, strategy, tradeoff, or decision-context gap remains unresolved",
        "financial_operational_gap": "material financial, KPI, forecast, budget, operational, capacity, or execution issue remains unresolved",
        "people_organization_gap": "material workforce, employment, compensation, succession, role, authority, or organizational issue remains unresolved",
        "legal_compliance_gap": "material legal, regulatory, contractual, fiduciary, governance, policy, or compliance issue remains unresolved",
        "risk_security_gap": "material strategic, cyber, privacy, safety, continuity, reputational, vendor, or concentration risk remains unresolved",
        "stakeholder_communications_gap": "material board, investor, employee, customer, partner, regulator, media, or disclosure issue remains unresolved",
        "confidentiality_provenance_gap": "material confidentiality, privilege, MNPI, conflict-of-interest, source, revision, approval, or provenance issue remains unresolved",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "executive governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "executive decision-support package approved for authorized human consideration"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
