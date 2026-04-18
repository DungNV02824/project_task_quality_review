from odoo import models, fields

class Project(models.Model):
    _inherit = 'project.project'

    quality_inspector_id = fields.Many2one(
        'res.users', 
        string='Quality Inspector', 
        help="User automatically assigned to tasks when they reach the Quality Review stage."
    )