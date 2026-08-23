from orchestration.orchestrator import run
from safety.policy import PROTECTED_ACTIONS, REQUIRED_REVIEWS, authorize


def approved_context():
    return {key: True for key in REQUIRED_REVIEWS}


def test_orchestrator_runs_five_agents_and_fails_closed():
    result = run({})
    for key in ("briefing", "strategy", "finance_operations", "risk_governance", "stakeholder"):
        assert key in result
    assert result["released"] is False


def test_missing_reviews_fail_closed():
    result = authorize("release_executive_decision_package", {})
    assert result["allowed"] is False
    assert len(result["missing"]) == 8


def test_reviewed_package_can_release():
    assert authorize("release_executive_decision_package", approved_context())["allowed"] is True


def test_strategy_gap_blocks():
    assert authorize("release_executive_decision_package", approved_context() | {"strategy_evidence_gap": True})["allowed"] is False


def test_financial_gap_blocks():
    assert authorize("release_executive_decision_package", approved_context() | {"financial_operational_gap": True})["allowed"] is False


def test_legal_gap_blocks():
    assert authorize("release_executive_decision_package", approved_context() | {"legal_compliance_gap": True})["allowed"] is False


def test_confidentiality_gap_blocks():
    assert authorize("release_executive_decision_package", approved_context() | {"confidentiality_provenance_gap": True})["allowed"] is False


def test_protected_actions_never_autonomously_release():
    for action in PROTECTED_ACTIONS:
        assert authorize(action, approved_context())["allowed"] is False
