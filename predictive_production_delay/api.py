import os, pickle, frappe
import pandas as pd
import numpy as np
from datetime import datetime

#Load Model
def load_model():
    model_path = os.path.join(frappe.get_app_path('predictive_production_delay'), 'ai_models', 'delay_model.pkl')
    with open(model_path, 'rb') as f:
        data = pickle.load(f)
    return data['model'], data['features']

# Extract Features
def extract_features(doc):
    planned_duration_days = 1
    if doc.planned_start_date and doc.expected_delivery_date:
        try:
            start = pd.to_datetime(doc.planned_start_date)
            end = pd.to_datetime(doc.expected_delivery_date)
            planned_duration_days = max((end - start).days, 1)
        except Exception:
            planned_duration_days = 1

    # Simulated data
    features = {
        "raw_materials_pct": 0.9,
        "machine_availability_pct": 0.4,
        "shift_capacity_pct": 0.85,
        "workforce_availability_pct": 0.2,
        "prior_delay_count": 1,
        "vendor_lead_time_days": 7,
        "complexity_enc": 1,
        "planned_duration_days": planned_duration_days,
    }

    for key, val in features.items():
        if val is None or (isinstance(val, float) and np.isnan(val)):
            features[key] = 0

    return features

#Predict
@frappe.whitelist()
def predict_production_order(work_order_name):
    doc = frappe.get_doc("Work Order", work_order_name)
    model, features = load_model()

    feature_data = extract_features(doc)
    X = pd.DataFrame([feature_data], columns=features)

    X = X.fillna(0)

    # Predict probability of delay
    try:
        prob = model.predict_proba(X)[:, 1][0] * 100
    except Exception as e:
        frappe.throw(f"Prediction failed: {e}")

    # Determine probable reason
    reason = []
    if feature_data["raw_materials_pct"] < 0.7:
        reason.append("Raw material shortage")
    if feature_data["machine_availability_pct"] < 0.8:
        reason.append("Machine downtime")
    if feature_data["workforce_availability_pct"] < 0.8:
        reason.append("Workforce shortage")

    predicted_reason = ", ".join(reason) if reason else "No major issue"
    risk_level = "High" if prob > 60 else "Medium" if prob > 30 else "Low"

    doc.db_set("delay_risk", risk_level)
    doc.db_set("ai_delay_probability", prob)
    doc.db_set("predicted_delay_reason", predicted_reason)

    frappe.msgprint(f"Predicted Delay Risk: {risk_level} ({prob:.1f}%)")

    return {"probability": prob, "risk": risk_level, "reason": predicted_reason}
