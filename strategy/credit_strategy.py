from typing import Dict, Any
from models.pd_scorecard import pd_scorecard
from models.lgd_scorecard import lgd_scorecard
from models.ead_scorecard import ead_scorecard

def run_credit_strategy(application: Dict[str, Any]) -> Dict[str, float]:
    """Main credit strategy orchestrator."""
    segment = application.get("segment", "retail")
    product_type = application.get("product_type", "card")

    # PD calculation
    if segment == "retail":
        pd = pd_scorecard(application)
    elif segment == "sme":
        pd = pd_scorecard(application)  # Could use SME-specific scorecard
    else:
        pd = pd_scorecard(application)

    # EAD calculation
    ead_input = {
        "current_balance": application.get("current_balance", 0.0),
        "credit_limit": application.get("credit_limit", application.get("loan_amount", 0.0)),
        "product_type": product_type,
    }
    ead = ead_scorecard(ead_input)

    # LGD calculation
    lgd_input = {
        "collateral_value": application.get("collateral_value", 0.0),
        "exposure_at_default": ead,
        "product_type": product_type,
        "seniority": application.get("seniority", "unsecured"),
    }
    lgd = lgd_scorecard(lgd_input)

    expected_loss = pd * lgd * ead

    return {
        "PD": pd,
        "LGD": lgd,
        "EAD": ead,
        "Expected_Loss": expected_loss,
    }
