{
    'name': "Hotel management",
    'depends': ['base', 'mail', 'account', 'base_automation'],
    'application': True,
    'version': '20.0.1.0.0',
    'author': "Ajnas P V",
    'license': 'LGPL-3',
    'data': [
        'security/user_groups.xml',

        'security/ir.access.csv',
        'views/hotel_rooms_views.xml',
        'views/hotel_facilities_views.xml',
        'views/hotel_rooms_facilities_views.xml',
        'views/hotel_foods_views.xml',
        'views/hotel_foods_category_views.xml',
        'views/hotel_accommodation_views.xml',
        'data/ir_sequence_data.xml',
        'views/hotel_guests_views.xml',
        'data/demo_hotel_rooms.xml',
        'data/demo_hotel_rooms_facilities.xml',
        'data/demo_hotel_food_categories.xml',
        'views/hotel_food_orders_views.xml',
        'wizard/hotel_food_order_quantity_wizard_views.xml',
        'views/hotel_food_order_lines_views.xml',
        'views/hotel_payments_views.xml',
        'data/ir_cron_data.xml',
        'views/res_partner_views.xml',
        'data/mail_template.xml',
        'data/ir_actions_data.xml',
<<<<<<< HEAD
=======
        'reports/hotel_report_template.xml',
        'reports/hotel_report_views.xml',
        'wizard/hotel_report_wizard_views.xml',

>>>>>>> dev

        'views/hotel_menus.xml',
    ]
}
