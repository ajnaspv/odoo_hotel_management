import json
from odoo import http
from odoo.http  import request
from odoo.http.dispatcher import serialize_exception
from odoo.http.stream import content_disposition
from odoo.tools import html_escape

class XLSXReportController(http.Controller):
    """Xlsx Report controller"""
    @http.route('/xlsx_reports', type='http', auth='user', methods=['POST'],
                csrf=False)
    def get_report_xlsx(self, model, options, output_format, report_name):
        """xlsx report"""
        report_obj = request.env[model].with_user(request.session.uid)
        options = json.loads(options)
        token = 'dummy-because-api-expects-one'
        try:
            if output_format == 'xlsx':
                response = request.make_response(
                    None,
                    headers=[
                        ('Content-Type', 'application/vnd.ms-excel'),
                        ('Content-Disposition', content_disposition(report_name + '.xlsx'))
                    ]
                )
                report_obj.get_xlsx_report(options, response)
            response.set_cookie('fileToken', token)
            return response
        except Exception as e:
            se = serialize_exception(e)
            error = {
                'code': 200,
                'message': 'Odoo Server Error',
                'data': se
            }
            return request.make_response(html_escape(json.dumps(error)))

class WebsiteHotelBookingForm(http.Controller):

    @http.route(['/website/hotelbooking/success'], type='http', auth="public", website=True)
    def booking_success(self, **kw):
        return request.render('hotel_management.hotel_success_form_template')

    @http.route('/dynamic_select/options', type='jsonrpc', auth='public')
    def get_options(self, facility_id=None, room_type_id=None):
        domain = [('state', '=', 'available')]
        if room_type_id:
            domain.append(('bed_type', '=', room_type_id))
        if facility_id:
            domain.append(('facilities_id', 'in', int(facility_id)))
        rooms = request.env['hotel.rooms'].sudo().search(domain)
        if not rooms:
            return []
        return [
            {'id': room['id'], 'label': room['room_number']}
            for room in rooms
        ]

    @http.route(['/website/hotelbooking/create'],  type='jsonrpc', auth='public', website=True)
    def create_customer(self, data):
        facility_ids = data['facility_ids']
        facility_ids = list(map(int, facility_ids)) if facility_ids else []
        request.env['hotel.accommodation'].sudo().create({
            'guest_id': request.env.user.partner_id.id,
            'check_in_date': data['check_in_date'],
            'expected_days': data['expected_days'],
            'bed_type': data['bed_type'] if data['bed_type'] !="" else None,
            'facility_ids': facility_ids,
            'state': 'draft',
        })

class WebsiteRooms(http.Controller):
    @http.route('/get_hotel_rooms',type='jsonrpc', auth='public', website=True)
    def get_hotel_rooms(self):
        result = request.env['hotel.rooms'].sudo().search_read(fields=['room_number', 'rent', 'image', 'id', 'facilities_id','bed_type'])
        for room in result:
            facility_ids = request.env['hotel.rooms.facilities'].sudo().browse(room['facilities_id'])
            room['facilities_ids_names'] = facility_ids.mapped('name')
        values = {
            'rooms': result,
           }
        return values

class WebsiteRooms(http.Controller):
    @http.route('/get_carousel_images',type='jsonrpc', auth='public', website=True)
    def get_carousel_images(self):
        result = request.env['hotel.gallery.images'].sudo().search_read(fields=['sequence', 'image']
        )
        values = {
            'images': result,
        }
        return values

class WebsiteFoodOrder(http.Controller):

    @http.route(['/website/hotel/food/order'], type='http', auth="public", website=True)
    def hotel_food_order(self, **kw):
        return request.render('hotel_management.hotel_website_food_order')

