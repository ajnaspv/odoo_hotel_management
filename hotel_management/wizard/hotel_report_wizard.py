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
    guest_id = fields.Many2one('res.partner',string="Guest")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('check_in', 'Check-In'),
        ('check_out', 'Check-Out'),
        ('cancelled', 'Cancelled'),
    ])

    def action_generate_report(self):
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