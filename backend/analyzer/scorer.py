SEVERITY_WEIGHTS = {
    "High": 30,
    "Medium": 15,
    "Low": 5,
}


def compute_raw_score(findings):
    total = 0
    for finding in findings:
        weight = SEVERITY_WEIGHTS[finding.severity.value]
        total += weight * finding.confidence

    return total


def normalize_score(raw_score):
    MAX_RAW_SCORE = 90
    return min(100, round((raw_score / MAX_RAW_SCORE) * 100))


def get_risk_level(score):
    if score <= 30:
        return "Low"

    if score <= 65:
        return "Medium"

    return "High"


def generate_summary(risk_level, findings):
    if not findings:
        return "No notable metadata inconsistencies were detected."

    if risk_level == "Low":
        return "The document has minor metadata signals, but no strong indication of metadata manipulation."

    if risk_level == "Medium":
        return (
            "The document has multiple metadata signals that may warrant manual review."
        )

    return "The document has strong metadata inconsistencies that should be reviewed carefully."


def score_findings(findings):
    raw_score = compute_raw_score(findings)
    score = normalize_score(raw_score)
    risk_level = get_risk_level(score)
    summary = generate_summary(risk_level, findings)

    return {"score": score, "risk_level": risk_level, "summary": summary}
