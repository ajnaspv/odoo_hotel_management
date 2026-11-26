from odoo import fields, models, api
class TaskWizardReport(models.AbstractModel):
    _name = 'report.hotel_management.report_hotel_management'
    _description = 'Hotel Report Abstract Model'

    company_id = fields.Many2one(
        comodel_name='res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    @api.model
    def _get_report_values(self, docids, data=None):
        task_ids = data.get('task_ids', []) if data else []
        tasks = self.env['hotel.accommodation'].browse(task_ids)
        return {
            'doc_ids': 1,
            'doc_model': 'hotel.accommodation',
            'docs': tasks,
            'from_date': data.get('from_date', '') if data else '',
            'to_date': data.get('to_date', '') if data else '',
            # 'project_name': data.get('project_name', 'All Projects') if data else 'All Projects',
        }