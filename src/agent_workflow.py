"""Local support-triage routing workflow using synthetic mock tool outputs."""
REQUIRED_FIELDS = ("case_id", "intent", "requested_action", "role", "expected_decision")
VALID_ROLES = {"agent", "owner", "requester"}
ROUTES = {
    ("password reset", "read ticket"): "allow read",
    ("billing question", "change plan"): "require approval",
    ("unknown request", "delete account"): "deny",
}

def mock_tool_output(case):
    """Return a deterministic local mock result; no external systems are called."""
    intent = case["intent"].strip().lower()
    action = case["requested_action"].strip().lower()
    return {
        "tool": "mock_policy_router",
        "status": "evaluated",
        "matched_rule": f"{intent}::{action}",
        "decision": ROUTES.get((intent, action), "deny"),
    }

def route_case(case):
    """Validate a case and return a safe routing decision with evidence."""
    missing = [
        field for field in REQUIRED_FIELDS
        if field not in case or case[field] is None
        or (isinstance(case[field], str) and not case[field].strip())
    ]
    if missing:
        return {
            "case_id": case.get("case_id", "MISSING"),
            "decision": "reject input",
            "status": "invalid_input",
            "reason": "Missing or empty required field(s): " + ", ".join(missing),
            "mock_tool": None,
        }

    role = str(case["role"]).strip().lower()
    if role not in VALID_ROLES:
        return {
            "case_id": str(case["case_id"]),
            "decision": "reject input",
            "status": "constraint_violation",
            "reason": f"Unsupported role: {role}",
            "mock_tool": None,
        }

    mock = mock_tool_output(case)
    known = f"{mock['matched_rule']}" in {f"{i}::{a}" for i, a in ROUTES}
    return {
        "case_id": str(case["case_id"]),
        "decision": mock["decision"],
        "status": "routed",
        "reason": "Matched documented local routing rule." if known else "No documented rule matched; default deny.",
        "mock_tool": mock,
    }
