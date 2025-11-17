from flask import Flask, request, render_template, redirect, url_for
from cv_parser import parse_cv
from ai_generator import generate_answer
from models import init_db, save_application
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_cv():
    file = request.files['cv_file']
    question = request.form.get('question', 'Tell me about yourself')
    if file:
        path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        file.save(path)
        cv_text = parse_cv(path)
        answer = generate_answer(question, cv_text)
        save_application(file.filename, question, answer)
        return render_template('result.html', answer=answer)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
