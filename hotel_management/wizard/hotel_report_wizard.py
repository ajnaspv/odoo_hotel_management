from odoo import fields, models, api

class HotelReportWizard(models.TransientModel):
    _name = 'hotel.report.wizard'
    company_id = fields.Many2one(
        comodel_name='res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    from_date = fields.Date(string="From Date")
    to_date = fields.Date(string="To Date")
    guest_id = fields.Many2one('res.partner',string="Guest", required=True)

    def action_generate_report(self):
        # self.env.cr.execute("""SELECT guest_id, check_in_date, check_out_date,state FROM hotel_accommodation""")
        # results = self.env.cr.fetchall()
        tasks = self.env['hotel.accommodation'].search([
            ('guest_id', '=', self.guest_id)
        ])
        data = {
            'from_date': str(self.from_date),
            'to_date': str(self.to_date),
            'task_ids': tasks.ids,
        }
        return self.env.ref('hotel_management.hotel_report_action').report_action(None, data=data)