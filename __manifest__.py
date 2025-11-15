{
    "name": "Repair Service",
    "version": "1.0",
    "summary": "Manage repair service tickets",
    "description": "Custom module to manage repair tickets for restaurants / services",
    "category": "Services",
    "author": "Your Name",
    "depends": ["base", "mail", "hr"],
    "data": [
        "security/ir.model.access.csv",
        "reports/repair_ticket_report.xml",
        "views/repair_service_views.xml",
        
       
    ],
    

    "installable": True,
    "application": True,
}
