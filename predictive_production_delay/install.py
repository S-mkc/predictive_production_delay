import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields as _create_custom_fields


def add_custom_fields():
    custom_fields = {
        "Work Order": [
            {"fieldname": "ai_delay_probability", "label": "AI Delay Probability (%)", "fieldtype": "Float", "insert_after": "status"},
            {"fieldname": "predicted_delay_reason", "label": "Predicted Delay Reason", "fieldtype": "Data", "insert_after": "ai_delay_probability"},
            {"fieldname": "delay_risk", "label": "Delay Risk", "fieldtype": "Select", "options": "\nLow\nMedium\nHigh", "insert_after": "predicted_delay_reason"},

            # Model input fields
            {"fieldname": "raw_materials_pct", "label": "Raw Materials Availability (%)", "fieldtype": "Float", "insert_after": "items"},
            {"fieldname": "machine_availability_pct", "label": "Machine Availability (%)", "fieldtype": "Float", "insert_after": "raw_materials_pct"},
            {"fieldname": "workforce_availability_pct", "label": "Workforce Availability (%)", "fieldtype": "Float", "insert_after": "machine_availability_pct"},
            {"fieldname": "shift_capacity_pct", "label": "Shift Capacity (%)", "fieldtype": "Float", "insert_after": "workforce_availability_pct"},
            {"fieldname": "vendor_lead_time_days", "label": "Vendor Lead Time (Days)", "fieldtype": "Int", "insert_after": "shift_capacity_pct"},
            {"fieldname": "prior_delay_count", "label": "Prior Delay Count", "fieldtype": "Int", "insert_after": "vendor_lead_time_days"},
            {"fieldname": "complexity", "label": "Order Complexity", "fieldtype": "Select", "options": "\nLow\nMedium\nHigh", "insert_after": "prior_delay_count"},
        ]
    }

    _create_custom_fields(custom_fields, update=True)
    frappe.db.commit()


def remove_custom_fields():
    custom_fields = [
        "ai_delay_probability",
        "predicted_delay_reason",
        "delay_risk",
        "raw_materials_pct",
        "machine_availability_pct",
        "workforce_availability_pct",
        "shift_capacity_pct",
        "vendor_lead_time_days",
        "prior_delay_count",
        "complexity"
    ]

    for fieldname in custom_fields:
        try:
            frappe.db.delete("Custom Field", {"dt": "Work Order", "fieldname": fieldname})
        except Exception as e:
            frappe.log_error(f"Error deleting custom field {fieldname}: {str(e)}")

    frappe.db.commit()
