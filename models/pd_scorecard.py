from typing import Dict, Any

def pd_scorecard(application: Dict[str, Any]) -> float:
    """PD scorecard with if-else scorebands."""
    score = 0

    # Credit score bands
    cs = application.get("credit_score", 0)
    if cs >= 780:
        score += 0
    elif cs >= 720:
        score += 20
    elif cs >= 660:
        score += 40
    elif cs >= 600:
        score += 70
    else:
        score += 100

    # DTI bands
    dti = application.get("dti", 0.0)
    if dti < 0.2:
        score += 0
    elif dti < 0.35:
        score += 15
    elif dti < 0.5:
        score += 35
    else:
        score += 60

    # Utilization bands
    util = application.get("utilization", 0.0)
    if util < 0.3:
        score += 0
    elif util < 0.6:
        score += 20
    elif util < 0.9:
        score += 40
    else:
        score += 70

    # Vintage
    mob = application.get("months_on_book", 0)
    if mob >= 36:
        score += 0
    elif mob >= 12:
        score += 10
    else:
        score += 25

    # Score to PD mapping
    if score <= 40:
        pd = 0.005
    elif score <= 80:
        pd = 0.015
    elif score <= 120:
        pd = 0.04
    elif score <= 160:
        pd = 0.08
    else:
        pd = 0.15

    return pd
