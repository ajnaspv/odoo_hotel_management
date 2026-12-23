{
    'name': "Hotel Website",
    'depends': ['base','portal','hotel_management','website','portal'],
    'version': '20.0.1.0.0',
    'author': "Ajnas P V",
    'license': 'LGPL-3',
    'data': [
        'views/snippets/hotel_banner_snippet_template.xml',
        'views/snippets/snippet_registration.xml',
        'views/snippets/hotel_booking_template.xml',
        'views/snippets/dynamic_snippet.xml',
        'data/data_food_order_portel_menu.xml',
        'views/web/food_order_views.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'hotel_website/static/src/interactions/hotel_booking.js',
            'hotel_website/static/src/interactions/dynamic_select.js',
            'hotel_website/static/src/interactions/hotel_rooms.js',
            'hotel_website/static/src/xml/hotel_rooms_snippet.xml',
            'hotel_website/static/src/interactions/gallery_image_carousel.js',
            'hotel_website/static/src/xml/hotel_gallery_carousel_snippet.xml',
            'hotel_website/static/src/interactions/food_order.js',
        ],
    },
}
