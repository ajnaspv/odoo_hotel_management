from odoo import fields, models, api
class HotelGalleryImages(models.Model):
    _name = 'hotel.gallery.images'
    _description = 'Gallery Images'
    _rec_name = 'sequence'

    company_id = fields.Many2one(
        comodel_name='res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    sequence = fields.Selection([
        ('first','First Gallery Image'),
        ('second','Second Gallery Image'),
        ('third','Third Gallery Image'),
        ('fourth','Fourth Gallery Image'),
        ('fifth','Fifth Gallery Image'),
    ],required=True)
    image = fields.Image(string='Image',required=True)

    # Constraints
    _check_sequence = models.Constraint(
        'UNIQUE(sequence)',
        'This Sequence has already one image. Please update existing one.',
    )