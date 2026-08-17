import frappe
def before_insert(doc, method):
    frappe.msgprint("Doc Event Triggered: Before Insert")
   

def before_validate(doc, method):
    print(type(doc))


def before_save(doc, method):
    frappe.msgprint("Doc Event Triggered: Before Save")
    

def after_insert(doc, method):
    frappe.msgprint("Doc Event Triggered: After Insert")


def on_update(doc, method):
    frappe.msgprint("Doc Event Triggered: on_update")


def before_rename(doc, method, old_name, new_name, merge):
    frappe.msgprint("Doc Event Triggered: Before Rename")


def after_rename(doc, method, old_name, new_name, merge):
    frappe.msgprint("Doc Event Triggered: After Rename")


def before_submit(doc, method):
    frappe.msgprint("Doc Event Triggered: Before Submit")


def on_submit(doc, method):
    frappe.msgprint("Doc Event Triggered: On Submit")


def before_cancel(doc, method):
    frappe.msgprint("Doc Event Triggered: Before Cancel")


def on_cancel(doc, method):
    frappe.msgprint("Doc Event Triggered: On Cancel")


def before_discard(doc, method):
    frappe.msgprint("Doc Event Triggered: Before Discard")


def on_discard(doc, method):
    frappe.msgprint("Doc Event Triggered: On Discard")


def on_trash(doc, method):
    frappe.msgprint("Doc Event Triggered: On Trash")


def after_delete(doc, method):
    frappe.msgprint("Doc Event Triggered: After Delete")
  


def before_update_after_submit(doc, method):
    frappe.msgprint("Doc Event Triggered: Before Save (Submitted Document)")


def on_update_after_submit(doc, method):
    frappe.msgprint("Doc Event Triggered: After Save (Submitted Document)")


def before_print(doc, print_settings, print_format):
    frappe.msgprint("Doc Event Triggered: Before Print")


def on_payment_authorized(doc, method):
    frappe.msgprint("Doc Event Triggered: On Payment Authorization")


def on_payment_paid(doc, method):
    frappe.msgprint("Doc Event Triggered: On Payment Paid")


def on_payment_failed(doc, method):
    frappe.msgprint("Doc Event Triggered: On Payment Failed")


def on_payment_charge_processed(doc, method):
    frappe.msgprint("Doc Event Triggered: On Payment Charge Processed")


def on_payment_mandate_charge_processed(doc, method):
    frappe.msgprint("Doc Event Triggered: On Payment Mandate Charge Processed")


def on_payment_mandate_acquisition_processed(doc, method):
    frappe.msgprint("Doc Event Triggered: On Payment Mandate Acquisition Processed")