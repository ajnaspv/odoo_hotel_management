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

    @http.route('/get_rooms_facilities', auth="public", type='jsonrpc',
                website=True)
    def get_rooms_facility(self):
        """Get the website categories for the snippet."""
        facilities = request.env['hotel.rooms.facilities'].sudo().search([])
        return facilities

    @http.route(['/website/hotelbooking/form'], type='http', auth="public", website=True)
    def customer_form(self, **kw):
        facilities = request.env['hotel.rooms.facilities'].sudo().search([])
        print(facilities)
        return request.render('hotel_management.hotel_booking_form_template', {'facilities': facilities})

    @http.route('/dynamic_select/options', type='jsonrpc', auth='public')
    def get_options(self, facility_id=None, room_type_id=None):
        print(facility_id,room_type_id)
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


    @http.route(['/website/hotelbooking/create'], type='http', auth="public", methods=['POST'], website=True, csrf=False)
    def create_customer(self, **post):
        facility_ids = request.httprequest.form.getlist('facility_select')
        facility_ids = list(map(int, facility_ids)) if facility_ids else []
        request.env['hotel.accommodation'].sudo().create({
            'guest_id': request.env.user.partner_id.id,
            'check_in_date': post.get('check_in'),
            'expected_days': post.get('expected_days'),
            'bed_type': post.get('room_type'),
            'facility_ids': facility_ids,
            'state': 'draft',
        })
        return request.render('hotel_management.hotel_success_form_template')