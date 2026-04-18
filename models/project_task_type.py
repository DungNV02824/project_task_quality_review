from odoo import models, fields

class ProjectTaskType(models.Model):
    _inherit = 'project.task.type'

    is_quality_review_stage = fields.Boolean(
        string='Is Quality Review Stage',
        help="If checked, tasks moving to this stage will automatically be assigned to the Project's Quality Inspector."
    )