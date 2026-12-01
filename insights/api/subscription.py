# Copyright (c) 2022, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import frappe


def get_subscription_key():
    try:
        return frappe.conf.sk_insights
    except Exception:
        return None


def get_subscription_info():
    return {}  # Zexton: no subscription checks with outside servers


@frappe.whitelist()
def trial_expired():
    subscription_info = get_subscription_info()
    if not subscription_info:
        return None
    plan = subscription_info.get("plan", "")
    expiry = frappe.utils.get_datetime(subscription_info.get("end_date", "3000-01-01"))
    return "trial" in plan.lower() and expiry < frappe.utils.now_datetime()
