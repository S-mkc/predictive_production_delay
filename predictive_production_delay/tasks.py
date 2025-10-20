import frappe
from frappe.utils.background_jobs import enqueue
from predictive_production_delay.api import predict_production_order

def predict_all_production_orders():
    pos = frappe.get_all("Production Order", filters={"status": ["not in", ["Completed", "Cancelled"]]}, pluck="name")
    for name in pos:
        enqueue(predict_production_order, name=name)
