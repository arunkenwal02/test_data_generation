from typing import Dict, Any
from strategy.credit_strategy import run_credit_strategy
import json

def route_application(app: Dict[str, Any]) -> Dict[str, float]:
    """Top-level router with country-based if-else logic."""
    country = app.get("country", "IN")
    
    if country == "IN":
        result = run_credit_strategy(app)
    elif country == "US":
        result = run_credit_strategy(app)  # Could use US-specific strategy
    else:
        result = run_credit_strategy(app)

    return result

if __name__ == "__main__":
    # Multiple test applications
    applications = [
        {
            "country": "IN",
            "segment": "retail",
            "product_type": "card",
            "credit_score": 670,
            "dti": 0.38,
            "utilization": 0.55,
            "months_on_book": 14,
            "current_balance": 25000.0,
            "credit_limit": 40000.0,
            "collateral_value": 5000.0,
            "seniority": "unsecured",
        },
        {
            "country": "US",
            "segment": "retail",
            "product_type": "mortgage",
            "credit_score": 720,
            "dti": 0.25,
            "utilization": 0.2,
            "months_on_book": 48,
            "current_balance": 150000.0,
            "credit_limit": 200000.0,
            "collateral_value": 220000.0,
            "seniority": "senior",
        },
        {
            "country": "IN",
            "segment": "sme",
            "product_type": "term_loan",
            "credit_score": 620,
            "dti": 0.45,
            "utilization": 0.8,
            "months_on_book": 6,
            "current_balance": 50000.0,
            "loan_amount": 50000.0,
            "collateral_value": 30000.0,
            "seniority": "secured",
        }
    ]

    print("🏦 BANK CREDIT STRATEGY - SCORECARD RESULTS\n")
    print("=" * 80)
    
    for i, app in enumerate(applications, 1):
        print(f"\n📋 Application {i}:")
        print(json.dumps(app, indent=2)[:200] + "...")
        
        result = route_application(app)
        print("\n📊 RESULTS:")
        for k, v in result.items():
            print(f"   {k:12}: {v:8.4f}")
        print("-" * 80)
    
    print("\n✅ All calculations complete. Expected Loss = PD × LGD × EAD")
