import frappe


def execute(filters=None):
    columns = [
        {
            "label": "Customer",
            "fieldname": "customer",
            "fieldtype": "Data",
            "width": 200
        },
        {
            "label": "Posting Date",
            "fieldname": "posting_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Grand Total",
            "fieldname": "grand_total",
            "fieldtype": "Currency",
            "width": 150
        }
    ]

    data = [
        {
            "customer": "ABC Ltd",
            "posting_date": "2026-09-01",
            "grand_total": 15000
        },
        {
            "customer": "XYZ Ltd",
            "posting_date": "2026-09-02",
            "grand_total": 22500
        },
        {
            "customer": "PQR Ltd",
            "posting_date": "2026-09-03",
            "grand_total": 18500
        }
    ]

    return columns, data

