{
    'name': 'Event Staffing Sales',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Manage sales related to event staffing',
    'description': 'This module allows you to manage sales related to event staffing, including creating sales orders for staffing services and tracking them.',
    'author': 'Bial Koubar',
    'depends': ['sale'],
    "data": [
        "security/ir.model.access.csv",
        "data/products.xml",
        "wizard/calculate_staffing_wizard_view.xml",
        "views/sale_menu.xml",
    ],
    
}