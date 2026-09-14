import frappe


@frappe.whitelist(allow_guest=True, rate_limit=5)
def limited_greeting():
    logger = frappe.logger()
    logger.info("Endpoint called.")

    frappe.response["message"] = "Hello, Rate Limited World!"
