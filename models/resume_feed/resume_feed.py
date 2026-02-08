from odoo import models,fields


class ResumeFeed(models.Model):
    _name = 'resume.feed'
    _description = 'Resume Feed'

    name = fields.Char(string="Name")
    email = fields.Char(string="Email")
    phone = fields.Char(string="Phone")
    skills = fields.Text(string="Skills")
    experience = fields.Text(string="Experience")
    summary = fields.Text(string="Summary")
    job_description_details = fields.Json(string="Job Description Details")  # Store JD details as JSON
    ai_summary = fields.Text(string="AI Summary")   
    ai_score = fields.Float(string="AI Score")  
    linkedin_profile = fields.Char(string="LinkedIn Profile")
    job_id = fields.Many2one('hr.job', string="Applied Job")
    