from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class Task(models.Model):
    _inherit = 'project.task'

    is_done = fields.Boolean(
        string='Quality review passed', 
        default=False, 
        tracking=True, 
        copy=False
    )
    quality_inspected_date = fields.Datetime(
        string='Quality Inspected Date', 
        readonly=True, 
        copy=False
    )
    
    stage_is_quality_review = fields.Boolean(
        related='stage_id.is_quality_review_stage', 
        string="Is QA Stage"
    )

    def action_mark_review_passed(self):
        """Action for the inspector to mark the task as passed."""
        for task in self:
            task.write({
                'is_done': True,
                'quality_inspected_date': fields.Datetime.now()
            })

    def write(self, vals):
        """Override write to auto-assign the QA Inspector upon stage change."""
        res = super(Task, self).write(vals)
        if 'stage_id' in vals:
            for task in self:
                if task.stage_is_quality_review and task.project_id.quality_inspector_id:
                    if task.project_id.quality_inspector_id not in task.user_ids:
                        task.sudo().write({
                            'user_ids': [(4, task.project_id.quality_inspector_id.id)]
                        })
        return res

    @api.constrains('state', 'stage_id', 'is_done')
    def _check_quality_review_passed(self):
        """Prevent task completion if QA is not passed."""
        for task in self:
            if task.project_id.quality_inspector_id and not task.is_done:
                is_task_completed = (task.state == '1_done') or (task.stage_id and task.stage_id.fold)
                if is_task_completed:
                    raise ValidationError(_(
                        "Workflow Error: Task cannot be moved to Done. "
                        "The Quality Inspector must click 'Mark review passed' first."
                    ))