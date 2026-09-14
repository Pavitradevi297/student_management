import frappe
from frappe.search.full_text_search import FullTextSearch
class SupportTicketSearch(FullTextSearch):
    def get_items_to_index(self):
        tickets = frappe.get_all("Support Ticket",fields=["name"])
        return [self.get_document_to_index(ticket.name) for ticket in tickets]
    def get_document_to_index(self, name):
        ticket = frappe.get_doc("Support Ticket", name)
        return frappe._dict(name=name,content=f"{ticket.subject or ''} {ticket.description or ''}")
    def parse_result(self, result):
        return result["name"] 