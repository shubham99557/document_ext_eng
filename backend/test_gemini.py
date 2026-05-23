from extractor import extract_text_from_pdf
from gemini_service import extract_resume_data

from utils import clean_json_response
from schemas import ResumeSchema

text = extract_text_from_pdf("../uploads/resume.pdf")

result = extract_resume_data(text)

cleaned_result = clean_json_response(result)

validated_data = ResumeSchema(**cleaned_result)

print(validated_data)