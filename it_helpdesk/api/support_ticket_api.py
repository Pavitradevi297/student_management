import frappe


@frappe.whitelist()
def support_ticket_api():
    tickets = frappe.get_all(
        "Support Ticket",
        fields=["name", "subject", "priority", "status"]
    )

    return tickets

# 1. GET - List all Support Tickets
@frappe.whitelist()
def support_ticket_api():
    tickets = frappe.get_all(
        "Support Ticket",
        fields=["name", "subject", "priority", "status"]
    )

    return tickets


# 2. GET - Get one Support Ticket
@frappe.whitelist()
def get_support_ticket(ticket_name):
    ticket = frappe.get_doc("Support Ticket", ticket_name)

    return {
        "name": ticket.name,
        "subject": ticket.subject,
        "priority": ticket.priority,
        "status": ticket.status
    }


# 3. POST - Create Support Ticket
@frappe.whitelist()
def create_support_ticket(subject, description, priority, status):
    ticket = frappe.get_doc({
        "doctype": "Support Ticket",
        "subject": subject,
        "description": description,
        "priority": priority,
        "status": status
    })

    ticket.insert()

    return {
        "name": ticket.name,
        "message": "Support Ticket created successfully"
    }


# 4. POST - Update Support Ticket
@frappe.whitelist()
def update_support_ticket(ticket_name, priority, status):
    frappe.db.set_value(
        "Support Ticket",
        ticket_name,
        {
            "priority": priority,
            "status": status
        }
    )

    return {
        "message": "Support Ticket updated successfully"
    }


# 5. POST - Delete Support Ticket
@frappe.whitelist()
def delete_support_ticket(ticket_name):
    frappe.delete_doc("Support Ticket", ticket_name)

    return {
        "message": "Support Ticket deleted successfully"
    }