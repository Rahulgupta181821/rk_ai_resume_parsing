import pdfplumber
# import docx2txt
# import json
# import base64
import spacy

import base64
import io
# from docx import Document
from groq import Groq


def extract_content(base64_string, file_extension='pdf'):
    # Decode the base64 data
    file_bytes = base64.b64decode(base64_string)
    file_io = io.BytesIO(file_bytes)
    
    ext = file_extension.lower().strip('.')
    print(f"Extracting content from file with extension: {ext}***************************\n\n\n")

    # 1. Handle PDF
    if ext == 'pdf':
        with pdfplumber.open(file_io) as pdf:
            return "\n".join(page.extract_text(x_tolerance=2, y_tolerance=2)  or "" for page in pdf.pages)

    # 2. Handle DOCX
    # elif ext == 'docx':
    #     doc = Document(file_io)
    #     return "\n".join([para.text for para in doc.paragraphs])

    # 3. Handle TXT
    elif ext == 'txt':
        return file_bytes.decode('utf-8')

    # 4. Handle legacy DOC
    elif ext == 'doc':
        # Note: .doc is binary and very hard to parse directly in Python.
        # Most developers use a subprocess to call 'antiword' or 'pandoc'.
        return "Legacy .doc requires a system-level converter like Pandoc."

    else:
        return "Unsupported file format."

def resume_analysis(resume_text, job_description,api_key):
    job_description = job_description if job_description else "No JD provided"
    prompt = f"""
As an expert Technical Recruiter, analyze the Resume against the Job Description (JD).
Perform the analysis in these steps:

STEP 1: Identify "Experience" vs "Projects". 
- "Experience" must have a Company Name and Dates. 
- "Projects" without dates are considered personal/academic.

STEP 2: Detailed Experience Math:
- Locate work periods. For example, "08/2022-11/2023" is 1 year and 3 months (1.25 years).
- Total all professional experience. Do not round down to 1 if it is 1.25.

STEP 3: Skill Scoring:
- Check for JD Must-haves: Python (Yes), Angular/React (No), Gen AI (No).
- Since the JD asks for 3-6 years and candidate has ~1.3, the rank should reflect a "Junior" match, but not a "0". Use a scale where a 1-year developer with the right tech gets a 30-50, not a 2.

Resume:
{resume_text}

Job Description:
{job_description}

Provide your response in JSON format:
{{
  "rank": <integer_0_to_100>,
  "skills": [<list>],
  "total_years_of_experience": <float>,
  "experience_duration": [
    {{"role": "Software Developer", "company": "Webkul", "duration": "1 year 9 months", "years": 1.75 years}}
  ],
  "project_category": [<list>],
  "short_summary": "Justify why 1.25 years was calculated and why the rank was chosen."
}}
"""

    client = Groq(api_key=api_key)
    completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
        "role": "user",
        "content": prompt,
        }
    ],
    temperature=0.1,
    response_format= {"type": "json_object" },
    )

    # for chunk in completion:
    return completion.choices[0].message.content or ""

    
