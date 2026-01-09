from typing import Dict, Any

def ead_scorecard(line: Dict[str, Any]) -> float:
    """EAD calculation with CCF rules."""
    balance = line.get("current_balance", 0.0)
    limit_ = line.get("credit_limit", balance)
    product_type = line.get("product_type", "revolver")

    unused = max(limit_ - balance, 0.0)
    utilization = balance / limit_ if limit_ > 0 else 1.0

    # CCF by product and utilization
    if product_type == "revolver":
        if utilization < 0.3:
            ccf = 0.75
        elif utilization < 0.7:
            ccf = 0.9
        else:
            ccf = 1.0
    elif product_type == "term_loan":
        ccf = 1.0
    else:
        ccf = 0.8

    ead = balance + ccf * unused
    return ead
