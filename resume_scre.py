import re
from PyPDF2 import PdfReader

class ResumeScreening:

    def read_pdf(self, file_path):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

    def get_keywords(self, text):
        text = text.lower()
        words = re.findall(r'[a-z]+', text)
        return set(words)

    def calculate_score(self, job_description, resume_pdf):
        resume_text = self.read_pdf(resume_pdf)

        job_words = self.get_keywords(job_description)
        resume_words = self.get_keywords(resume_text)

        matched = job_words & resume_words
        score = (len(matched) / len(job_words)) * 100

        return round(score, 2)
