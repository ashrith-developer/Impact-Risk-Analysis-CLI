DOMAIN_MAP = {
    "validate_pos_paid_amount": "Validation & Authorization",
    "validate_approving_authority": "Authorization Control",
    "check_prev_docstatus": "Validation & Authorization",

    "update_prevdoc_status": "Document Workflow Propagation",
    "update_billing_status_in_dn": "Document Workflow Propagation",

    "update_stock_ledger": "Inventory & Stock",
    "repost_future_sle_and_gle": "Inventory & Accounting",

    "make_gl_entries": "Accounting & Ledger",
    "check_credit_limit": "Credit & Risk Control",

    "make_loyalty_point_entry": "Customer Rewards & Loyalty",
    "apply_loyalty_points": "Customer Rewards & Loyalty",

    "update_project": "Cross-Module Updates",
}

def classify_calls(calls):
    return [(c, DOMAIN_MAP.get(c, "General Workflow")) for c in calls]
