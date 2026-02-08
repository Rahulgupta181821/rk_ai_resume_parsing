from odoo import models, fields, api
from ..analyzer import extract_content, resume_analysis
import logging
_logger = logging.getLogger(__name__)
class ResumeImport(models.TransientModel):
    _name = 'resume.import'
    _description = 'AI Resume Import'

    res_file = fields.Binary(string="Upload Resume", required=True)
    job_id = fields.Many2one('hr.job', string="Applied Job") # Optional: user can pick a job
    resume_filename = fields.Char(string="Resume Filename") 
    resume_details = fields.Json(string="Parsed Resume Details")  # Store parsed data as JSON

    def action_parse_resume(self):
        api_key  = "api_key"  # Replace with your actual API key or fetch from config
        # _logger.info(f"\n\nResume file received: {self.res_file}++++++++job_id++{self.job_id if self.job_id else 'No Job Selected'}")
        job_description_details = self.get_job_description(self.job_id) if self.job_id else "No JD provided"
        _logger.info(f"\n\nJob Description Details: {job_description_details} ********\n\n")
        
        extracted_text = extract_content(self.res_file,self.resume_filename.split('.')[-1])  # Assuming PDF for now; you can enhance to detect file type
        # print("Extracted Resume Text:", extracted_text)  # Debug: Check extracted text in logs
        job_description = job_description_details if self.job_id else "No JD provided"
        ai_data = resume_analysis(extracted_text,  job_description, api_key)
        self.resume_details = ai_data  # Store AI data in the wizard field
        print("AI Analysis Result:", ai_data)  # Debug: Check AI output in logs
        # 1. Your AI Logic here (extract text, call Groq)
        # 2. Extract JSON data (name, email, skills, experience)
        
        # 3. Create the Applicant
        # new_applicant = self.env['hr.applicant'].create({
        #     'name': f"Application from {ai_data.get('name')}",
        #     'partner_name': ai_data.get('name'),
        #     'email_from': ai_data.get('email'),
        #     'job_id': self.job_id.id,
        #     'description': f"AI Summary: {ai_data.get('short_summary')}",
        #     # Map other AI fields...
        # })

        # # 4. Open the newly created applicant form
        # return {
        #     'type': 'ir.actions.act_window',
        #     'res_model': 'hr.applicant',
        #     'view_mode': 'form',
        #     'res_id': new_applicant.id,
        #     'target': 'current',
        # }

    def get_job_description(self, job_id):
        data  = {}
        if job_id:
            data['title'] = job_id.name
            data['description'] = job_id.description
            data['job_type'] = job_id.contract_type_id.display_name if job_id.contract_type_id else ""
            data['experience'] = job_id.experience if hasattr(job_id, 'experience') else ""
            data['skills'] = [skill.skill_id.display_name for skill in job_id.current_job_skill_ids] if job_id.current_job_skill_ids  else []
            data['job_location'] = job_id.address_id.display_name if job_id.address_id else ""
            data['department'] = job_id.department_id.display_name if job_id.department_id else ""
            data['company_name'] = job_id.company_id.name if job_id.company_id else ""
            data['job_details'] = job_id.job_details if hasattr(job_id, 'job_details') else ""
        return data
             # You can add more fields as needed