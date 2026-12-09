import io
import json
from dateutil.rrule import rrule, DAILY

from odoo.orm import query
from odoo.tools import date_utils, json_default
from odoo import fields, models, api
from odoo.exceptions import ValidationError
from datetime import datetime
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
    guest_ids = fields.Many2many('res.partner',string="Guest")
    accommodation_ids = fields.Many2many('hotel.accommodation',string="Accommodation")
    field_id = fields.Integer( compute='_compute_field_id', store=True)
    state_ids = fields.Many2many('ir.model.fields.selection',string="State",domain="[('field_id', '=', field_id)]")

    def _compute_field_id(self):
        result = self.env["ir.model.fields"].search([
            ('model', '=', 'hotel.accommodation'),
            ('name', 'in', 'state')
        ])
        self.field_id = result.id

    def sql_query(self):
        """handle the query creation based on conditions
        execute query and return data"""
        query = """SELECT hotel_accommodation.guest_id,
                          hotel_accommodation.check_in_date,
                          hotel_accommodation.check_out_date,
                          hotel_accommodation.state,
                          res_partner.name
                   FROM hotel_accommodation
                            JOIN res_partner ON hotel_accommodation.guest_id = res_partner.id
                   WHERE 1 = 1"""
        params = []
        if self.from_date:
            query += """ AND hotel_accommodation.check_in_date >= %s"""
            params.append(self.from_date)
        if self.to_date:
            query += """ AND hotel_accommodation.check_in_date <= %s"""
            params.append(self.to_date)
        if self.guest_ids:
            guest_param=[]
            query += """ AND hotel_accommodation.guest_id in %s"""
            for guest in self.guest_ids:
                guest_param.append(guest.id)
            params.append(tuple(guest_param))
        if self.state_ids:
            state_param = []
            query += """ AND hotel_accommodation.state in %s"""
            for state in self.state_ids:
                state_param.append(state.value)
            params.append(tuple(state_param))
        if self.from_date and self.to_date:
            if self.from_date > self.to_date:
                raise ValidationError('From Date must be earlier than To Date.')

        self.env.cr.execute(query, params)
        results = self.env.cr.dictfetchall()
        return results

    def action_generate_pdf_report(self):
        """ Generate report button action
        Fetch datas from database and pass to abstract model"""
        guest_name = ''
        if (len(self.guest_ids))==1:
            guest_name=self.guest_ids.name
        data = {
            'from_date': str(self.from_date),
            'to_date': str(self.to_date),
            'guest_name': guest_name,
            'results': self.sql_query()
        }
        return self.env.ref('hotel_management.hotel_report_action').report_action(None, data=data)

    def action_generate_xlsx_report(self):
        """ Generate xlsx report button action
               call the xlsx report action"""
        guest_name = ''
        if (len(self.guest_ids))==1:
            guest_name=self.guest_ids.name
        if self.from_date and self.to_date:
            if self.from_date > self.to_date:
                raise ValidationError('From Date must be earlier than To Date.')

        data = {
            'from_date': str(self.from_date),
            'to_date': str(self.to_date),
            'guest_ids': self.guest_ids,
            'guest_name': guest_name,
            'docs': self.sql_query(),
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
        """Creating xlsx report
        fetch data from db, write values into xlsx sheet
        generate xlsx report
        """
        docs = data['docs']
        sl_no=0
        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('docs')
        left_cell_format = workbook.add_format(
            {'font_size': 12, 'align': 'left'})
        right_cell_format = workbook.add_format(
            {'font_size': 12, 'align': 'right'})
        head = workbook.add_format(
            {'bold': True, 'font_size': 18, 'align': 'center'})
        headings = workbook.add_format(
            {'bold': True, 'font_size': '11px', 'align': 'left', 'font_color': '#000000'})
        sheet.merge_range('C2:G3', 'Hotel Management Report', head)
        sheet.set_column('C:C', 10,headings)
        sheet.set_column('D:E', 30,headings)
        sheet.set_column('F:G', 30,headings)
        sheet.set_column('H:I', 30,headings)
        sheet.set_column('J:J', 10,headings)
        row=6
        col=2
        if data['from_date'] != 'False':
            sheet.write(row - 2, col + 2, 'Report From: ' + data['from_date'],headings)
        if data['to_date'] != 'False':
            sheet.write(row - 2, col + 3, 'Report Till: ' + data['to_date'],headings)
        if (data['guest_name']) != '':
            sheet.write(row - 2, col + 1, 'Guest Name: ' + data['guest_name'],headings)

        sheet.write(row,col,'SL/No')
        sheet.write(row, col+1, 'Guest Name')
        sheet.write(row, col+2, 'State')
        sheet.write(row, col+3, 'Check In Date & Time')
        sheet.write(row, col+4, 'Check Out Date & Time')

        for doc in docs:
            sl_no+=1
            row+=1
            if doc['check_in_date']:
                check_in_date=str(doc['check_in_date'])
            else:
                check_in_date=''
            if doc['check_out_date']:
                check_out_date=str(doc['check_out_date'])
            else:
                check_out_date=''

            sheet.write(row, col, sl_no,left_cell_format)
            sheet.write(row, col + 1, doc['name'],left_cell_format)
            sheet.write(row, col + 2, doc['state'], left_cell_format)
            sheet.write(row, col + 3, check_in_date,right_cell_format)
            sheet.write(row, col + 4, check_out_date,right_cell_format)

        workbook.close()
        output.seek(0)
        response.stream.write(output.read())
        output.close()
