from odoo import models, fields

class HrJob(models.Model):
    _inherit = 'hr.job'

    experience = fields.Char(
        string='Experience', 
        help="Example: 01-03 Years, 6 Months - 2 Years",
        
    )