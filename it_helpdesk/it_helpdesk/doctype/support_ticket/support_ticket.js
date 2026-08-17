// Copyright (c) 2026, Pavitradevi and contributors
// For license information, please see license.txt

frappe.ui.form.on("Support Ticket", {
	refresh(frm) {
       let priority = "High";
       let status = "Open";
       console.log(priority);
       console.log(status);
    },
   priority(frm)
   { if(frm.doc.priority=="Low SLA")
 {
   frappe.msgprint("Low priority");
 }
   },
});
