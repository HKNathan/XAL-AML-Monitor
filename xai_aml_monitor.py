def xai_aml_monitor(amount, frequency, beneficiary_known, cross_border, genai_risk_score):
    risk_score = 0
    reasons = []
    
    if amount > 500000:
        risk_score += 45
        reasons.append("High transaction amount (> HK$500k)")
    if frequency > 3:
        risk_score += 30
        reasons.append("Unusual transaction frequency")
    if not beneficiary_known:
        risk_score += 25
        reasons.append("Unknown beneficiary (possible synthetic identity / deepfake)")
    if cross_border:
        risk_score += 20
        reasons.append("Cross-border transaction")
    if genai_risk_score > 0.6:   # Simulated GenAI deepfake risk
        risk_score += 15
        reasons.append("High GenAI deepfake risk detected in onboarding")
    
    if risk_score >= 60:
        status = "FLAGGED for AML Review"
        color = "RED"
    else:
        status = "PASSED"
        color = "GREEN"
    
    print(f"=== ZA Bank AML + XAI Monitor ===")
    print(f"Transaction Details: Amount=HK${amount:,} | Freq={frequency} | Known Beneficiary={beneficiary_known}")
    print(f"GenAI Risk Score: {genai_risk_score:.2f}")
    print(f"\nRisk Score: {risk_score}% → {status}")
    print("Top Contributing Factors (XAI Explanation):")
    for r in reasons:
        print(f"• {r}")
    print(f"Recommendation: {'Manual review required' if risk_score >= 60 else 'Auto-approved'}")

# Demo Runs
print("Demo 1 - Normal Transaction:")
xai_aml_monitor(12000, 1, True, False, 0.2)

print("\n" + "="*60)

print("Demo 2 - Suspicious (GenAI deepfake scenario):")
xai_aml_monitor(950000, 5, False, True, 0.75)