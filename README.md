# Predictive Production Delay — ERPNext Manufacturing AI Integration

## Overview

`predictive_production_delay` is a custom Frappe app built to predict the likelihood of delay in a new production order and flag it early in ERPNext.

It extends the **Manufacturing (Work Order)** workflow to automatically predict potential production delays and flag high-risk orders.

This solution is designed to help manufacturing users proactively identify issues such as:
- Raw material shortages  
- Machine downtime  
- Workforce unavailability  

The system automatically calculates a **Delay Probability (%)** and **Predicted Delay Reason** for every Work Order.

---

## Features

1. Extends the **Work Order** Doctype with:
- `AI Delay Probability` (%)
- `Predicted Delay Reason`
- `Delay Risk` (Low / Medium / High)

2. Backend Logic:
- Runs a trained predictive model (stored as `.pkl` file)
- Uses rule-based conditions to highlight reasons for delay
- Updates Work Order fields in real time

3. Workflow Integration:
- Predict delay via command or scheduler
- Color-coded list view for quick visual alerts

4. Deployment-ready files:
- `Procfile`, `Dockerfile`, `pyproject.toml`, `requirements.txt`

---

## Architecture Flow

```mermaid
flowchart TD
A[Simulated Dataset & Model] --> B[Trained Delay Model (.pkl)]
B --> C[ERPNext App Integration]
C --> D[Work Order Doctype Fields Updated]
D --> E[UI Highlights Risk Color]
