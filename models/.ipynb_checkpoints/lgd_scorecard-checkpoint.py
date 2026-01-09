from typing import Dict, Any

def lgd_scorecard(exposure: Dict[str, Any]) -> float:
    """LGD scorecard with if-else rules."""
    score = 0

    ead = exposure.get("exposure_at_default", 0.0)
    coll = exposure.get("collateral_value", 0.0)
    product_type = exposure.get("product_type", "other")
    seniority = exposure.get("seniority", "unsecured")

    # Collateral coverage
    coverage = coll / ead if ead > 0 else 0.0
    if coverage >= 1.2:
        score += 0
    elif coverage >= 0.8:
        score += 20
    elif coverage >= 0.5:
        score += 40
    else:
        score += 70

    # Product type
    if product_type == "mortgage":
        score += 10
    elif product_type in ("auto", "secured_loan"):
        score += 20
    elif product_type in ("card", "personal_loan"):
        score += 40
    else:
        score += 30

    # Seniority
    if seniority == "senior":
        score += 0
    elif seniority == "secured":
        score += 10
    elif seniority == "subordinated":
        score += 30
    else:
        score += 50

    # Score to LGD mapping
    if score <= 40:
        lgd = 0.2
    elif score <= 80:
        lgd = 0.35
    elif score <= 120:
        lgd = 0.5
    else:
        lgd = 0.7

    return lgd
