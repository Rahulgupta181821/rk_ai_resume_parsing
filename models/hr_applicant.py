from odoo import api, fields, models, tools
from odoo.tools.translate import _

class HrApplicantInherit(models.Model):
    _inherit = 'hr.applicant'

    def action_upload_resume(self):
        # Placeholder for the actual resume upload and parsing logic
        self.ensure_one()
        return {
            "name": _("Parse and Upload Resume"),
            "type": "ir.actions.act_window",
            "res_model": "parse.upload.resume",
            "view_mode": "form",
            "target": "new",
            "context": {
                "default_applicant_id": self.id,
                "default_job_id": self.job_id.id,
            },
        }


    # def action_talent_pool_stat_button(self):
    #     self.ensure_one()
    #     # If the applicant has other applications linked to pool but for some
    #     # reason this applicant is not linked to that account then link it
    #     if not self.pool_applicant_id:
    #         self.link_applicant_to_talent()
    #     return {
    #         "type": "ir.actions.act_window",
    #         "res_model": "hr.applicant",
    #         "view_mode": "form",
    #         "target": "current",
    #         "res_id": self.pool_applicant_id.id,
    #     }