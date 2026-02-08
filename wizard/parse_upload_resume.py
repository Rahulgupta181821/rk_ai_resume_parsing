from odoo import fields, models
from logging import getLogger
_logger = getLogger(__name__)

class ParseUploadResume(models.TransientModel):
    _name = "parse.upload.resume"
    _description = "Parse and Upload Resume"

    # applicant_ids = fields.Many2many("hr.applicant", string="Applications", required=True)
    # job_ids = fields.Many2many("hr.job", string="Job Positions", required=True)
    resume_file = fields.Binary(string="Resume File", required=True)
    resume_filename = fields.Char(string="Resume Filename") 
    applicant_id = fields.Many2one("hr.applicant", string="Application", required=True)
    job_id = fields.Many2one("hr.job", string="Job Position", required=True)
    parsed_data = fields.Json(string="Parsed Data")


    def action_parse_upload_resume(self):
        # Placeholder for the actual resume parsing and application creation logic
        # for record in self:
        #     # Here you would add the logic to parse the resume using AI capabilities
        #     # and create or update the hr.applicant record accordingly.
        #     pass
        _logger.info(f"\n\nResume file received: {self.resume_file}++++++++resume_filename++{self.resume_filename} ********\n\n\n")
        _logger.info("\n\nParsing resume for applicant ID: %s, job ID: %s", self.applicant_id.id, self.job_id.id)

    