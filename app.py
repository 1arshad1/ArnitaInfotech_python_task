from flask import Flask, render_template, request
import os
from resume_scre import ResumeScreening

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

screening = ResumeScreening()

@app.route('/', methods=['GET', 'POST'])
def index():
    score = None

    if request.method == 'POST':
        job_description = request.form['job_description']
        resume = request.files['resume']

        resume_path = os.path.join(app.config['UPLOAD_FOLDER'], resume.filename)
        resume.save(resume_path)

        score = screening.calculate_score(job_description, resume_path)

    return render_template('index.html', score=score)

if __name__ == '__main__':
    os.makedirs('uploads', exist_ok=True)
    app.run(debug=True)
