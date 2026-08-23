from AGENTS import briefing_agent, finance_operations_agent, risk_governance_agent, stakeholder_agent, strategy_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "briefing": briefing_agent.run(case),
        "strategy": strategy_agent.run(case),
        "finance_operations": finance_operations_agent.run(case),
        "risk_governance": risk_governance_agent.run(case),
        "stakeholder": stakeholder_agent.run(case),
    }
    governance = authorize("release_executive_decision_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
