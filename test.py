from resume_scre import ResumeScreening
import os

def test_with_pdf():
    rs = ResumeScreening()

    #Job Description
    job_description = """
    Job Role: Software QA Engineer

    We are looking for a Software QA Engineer with knowledge of manual testing and automation testing.
    The candidate should have experience in Selenium, test case design, defect reporting, regression testing, and web application testing.

    Required Skills:

    Python

    Selenium

    Manual Testing

    Automation Testing

    SQL / MySQL

    HTML, CSS, JavaScript

    Bug Tracking

    Functional Testing

    Regression Testing

    Git / GitHub
    """

    # put your pdf name here
    pdf_path = "add_your_resume.pdf"   

    if not os.path.exists(pdf_path):
        print("PDF file not found!")
        return
    score = rs.calculate_score(job_description, pdf_path)

    print("Match Score:", score, "%")
    assert score >= 0
    print("TEST PASSED ✅")

test_with_pdf()
