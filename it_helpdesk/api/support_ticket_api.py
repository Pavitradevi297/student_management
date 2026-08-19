import frappe
from frappe.query_builder import DocType
@frappe.whitelist()
def update_support_tickets():
    SupportTicket = DocType("Support Ticket")
    AgentGroup = DocType("Agent Group")
    query = (
        frappe.qb.from_(SupportTicket)
        .join(AgentGroup)
        .on(SupportTicket.agent_group == AgentGroup.name)
        .select(
            SupportTicket.name,
            SupportTicket.subject,
            SupportTicket.priority,
            SupportTicket.status,
            SupportTicket.agent_group,
            AgentGroup.group_name
        )
        .limit(5)
    )
    results = query.run(as_dict=True)
    if not results:
        return {
            "message": "No Support Tickets found",
            "data": []
        }
    first_ticket = frappe.get_doc(
        "Support Ticket",
        results[0]["name"]
    )

    first_ticket.priority = "High SLA"
    first_ticket.save()
    for ticket in results:
        frappe.db.set_value(
            "Support Ticket",
            ticket["name"],
            "sla_status",
            "Warning"
        )
    return {
        "message": "Support Tickets updated successfully",
        "count": len(results),
        "data": results
    }