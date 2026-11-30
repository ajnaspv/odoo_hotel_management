import io
import json
from dateutil.rrule import rrule, DAILY
from odoo.tools import date_utils, json_default
from odoo import fields, models, api
from odoo.exceptions import ValidationError
from datetime import datetime, date
try:
    from odoo.tools.misc import xlsxwriter
except ImportError:
    import xlsxwriter

class HotelReportWizard(models.TransientModel):
    _name = 'hotel.report.wizard'
    company_id = fields.Many2one(
        comodel_name='res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    from_date = fields.Date(string="From Date")
    to_date = fields.Date(string="To Date")
    guest_id = fields.Many2one('res.partner',string="Guest")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('check_in', 'Check-In'),
        ('check_out', 'Check-Out'),
        ('cancelled', 'Cancelled'),
    ])

    def action_generate_pdf_report(self):
        """ Generate report button action
        Fetch datas from database and pass to abstract model"""
        query = """SELECT hotel_accommodation.guest_id,
                          hotel_accommodation.check_in_date,
                          hotel_accommodation.check_out_date,
                          hotel_accommodation.state,
                          res_partner.name
                   FROM hotel_accommodation
                            JOIN res_partner ON hotel_accommodation.guest_id = res_partner.id WHERE 1=1
                """
        params = []
        if self.from_date:
            query += """ AND hotel_accommodation.check_in_date >= %s"""
            params.append(self.from_date)
        if self.to_date:
            query += """ AND hotel_accommodation.check_in_date <= %s"""
            params.append(self.to_date)
        if self.guest_id:
            query += """ AND hotel_accommodation.guest_id = %s"""
            params.append(self.guest_id.id)
        if self.state:
            query += """ AND hotel_accommodation.state in (%s)"""
            params.append(self.state)
        if self.from_date and self.to_date:
            if self.from_date > self.to_date:
                raise ValidationError('From Date must be earlier than To Date.')

        self.env.cr.execute(query,params)
        results = self.env.cr.dictfetchall()

        tasks = self.env['hotel.accommodation'].search([
            ('guest_id', '=', self.guest_id)
        ])
        data = {
            'from_date': str(self.from_date),
            'to_date': str(self.to_date),
            'state': self.state,
            'task_ids': tasks.ids,
            'guest_name': self.guest_id.name,
            'results': results
        }
        return self.env.ref('hotel_management.hotel_report_action').report_action(None, data=data)

    def action_generate_xlsx_report(self):
        if self.from_date and self.to_date:
            if self.from_date > self.to_date:
                raise ValidationError('From Date must be earlier than To Date.')

        data = {
            'from_date': str(self.from_date),
            'to_date': str(self.to_date),
            'state': self.state,
            'guest_name': self.guest_id.name,
        }
        return {
            'type': 'ir.actions.report',
            'data': {'model': 'hotel.report.wizard',
                     'options': json.dumps(data, default=json_default),
                     'output_format': 'xlsx',
                     'report_name': 'Hotel Accommodation Report',
                     },
            'report_type': 'xlsx',
        }

    def get_xlsx_report(self, data, response):
        query = """SELECT hotel_accommodation.guest_id,
                          hotel_accommodation.check_in_date,
                          hotel_accommodation.check_out_date,
                          hotel_accommodation.state,
                          res_partner.name
                   FROM hotel_accommodation
                            JOIN res_partner ON hotel_accommodation.guest_id = res_partner.id \
                   WHERE 1 = 1
                """
        params = []
        if self.from_date:
            query += """ AND hotel_accommodation.check_in_date >= %s"""
            params.append(self.from_date)
        if self.to_date:
            query += """ AND hotel_accommodation.check_in_date <= %s"""
            params.append(self.to_date)
        if self.guest_id:
            query += """ AND hotel_accommodation.guest_id = %s"""
            params.append(self.guest_id.id)
        if self.state:
            query += """ AND hotel_accommodation.state in (%s)"""
            params.append(self.state)
        if self.from_date and self.to_date:
            if self.from_date > self.to_date:
                raise ValidationError('From Date must be earlier than To Date.')

        self.env.cr.execute(query, params)
        docs = self.env.cr.dictfetchall()
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('docs')
        head = workbook.add_format(
            {'bold': True, 'font_size': 24, 'align': 'center'})
        sheet.merge_range('C3:K5', 'Hotel Management Report', head)

        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()
