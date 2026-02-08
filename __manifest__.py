{
    'name': 'HR AI ATS Recruitment',
    'version': '19.0.0',
    'summary': 'AI-Powered Recruitment & Resume Parsing System for ATS',
    'description': """
        This module integrates AI capabilities into the recruitment process,
        enhancing the applicant tracking system (ATS) with features such as
        automated resume screening, candidate ranking, and interview scheduling.
    """,    
    'category': 'Human Resources',
    # 'author': 'Your Company',
    # 'website': 'https://www.yourcompany.com',
    # 'license': 'LGPL-3',       
    'depends': [
        'hr',
        'hr_recruitment',
        'mail',
        'base_automation',
    ],  
    'data': [
        'security/ir.model.access.csv',
        'wizard/resume_import.xml',
        # 'views/hr_job_views.xml',
        'views/hr_job.xml',
        'views/resume_feed_views/resume_feed.xml',
        # 'views/inherit_hr_applicant_view_form.xml',
        # 'wizard/parse_upload_resume_views.xml',
        # 'data/automation_data.xml',
    ],  
    'installable': True,        
    "pre_init_hook": "pre_init_check",
}