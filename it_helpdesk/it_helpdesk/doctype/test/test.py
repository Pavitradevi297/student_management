# Copyright (c) 2026, Pavitradevi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class test(Document):
    def before_insert(self):
        frappe.msgprint("Doc Event Triggered: Heloo from hook")
    def before_save(self):
        if not self.description:
            self.description="Default Description"
    
def custom_logic(doc, method=None):
    frappe.msgprint("Hook executed!")
