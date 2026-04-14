# XAI AML Monitor

Explainable AI Layer for Anti-Money Laundering Transaction Monitoring

This repository contains the technical demonstration script developed as part of a group project in Information Systems Audit and Control.

The script implements a simple Explainable AI (XAI) rule-based engine for AML transaction monitoring. It calculates risk scores and provides transparent "Top Contributing Factors" explanations — helping reduce false positives and detect potential GenAI-enabled deepfake or synthetic identity fraud.

### Project Context
As part of the assessment of Generative AI adoption, this demo supports the technical recommendation to implement an XAI layer for AML processes. It aligns with:
- COBIT 2019 (APO12 Risk Management, DSS05 Security, MEA03 Compliance)
- NIST AI RMF 1.0 (Map → Measure → Manage)
- HKMA GenAI Sandbox guidance on anti-fraud and responsible AI

### Features
- Rule-based risk scoring with clear XAI-style explanations
- Detection of high-risk scenarios (high amount, unusual frequency, unknown beneficiary, cross-border, GenAI deepfake risk)
- Clean, readable console output suitable for academic presentations and live demos
- No external dependencies — runs with standard Python

### How to Run
python xai_aml_monitor.py