from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'quiz_master_secret_key_2025'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///quiz_master.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    qualification = db.Column(db.String(100), nullable=False)
    dob = db.Column(db.Date, nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    chapters = db.relationship('Chapter', backref='subject', lazy=True)

class Chapter(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    quizzes = db.relationship('Quiz', backref='chapter', lazy=True)

class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    chapter_id = db.Column(db.Integer, db.ForeignKey('chapter.id'), nullable=False)
    date_of_quiz = db.Column(db.Date, nullable=False)
    time_duration = db.Column(db.String(10), nullable=False)  # HH:MM format
    remarks = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    questions = db.relationship('Question', backref='quiz', lazy=True)

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    question_statement = db.Column(db.Text, nullable=False)
    option1 = db.Column(db.String(200), nullable=False)
    option2 = db.Column(db.String(200), nullable=False)
    option3 = db.Column(db.String(200), nullable=False)
    option4 = db.Column(db.String(200), nullable=False)
    correct_option = db.Column(db.Integer, nullable=False)  # 1, 2, 3, or 4

class Score(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quiz.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    time_stamp_of_attempt = db.Column(db.DateTime, default=datetime.utcnow)
    total_scored = db.Column(db.Integer, nullable=False)
    total_questions = db.Column(db.Integer, nullable=False)

# Initialize database and create admin
def init_db():
    with app.app_context():
        db.create_all()
        
        # Create admin user if not exists
        admin = User.query.filter_by(is_admin=True).first()
        if not admin:
            admin = User(
                username='admin@quizmaster.com',
                password=generate_password_hash('admin123'),
                full_name='Quiz Master Admin',
                qualification='Administrator',
                dob=datetime(1990, 1, 1).date(),
                is_admin=True
            )
            db.session.add(admin)
            db.session.commit()

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['is_admin'] = user.is_admin
            
            if user.is_admin:
                return redirect(url_for('admin_dashboard'))
            else:
                return redirect(url_for('user_dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        full_name = request.form['full_name']
        qualification = request.form['qualification']
        dob = datetime.strptime(request.form['dob'], '%Y-%m-%d').date()
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return render_template('register.html')
        
        user = User(
            username=username,
            password=generate_password_hash(password),
            full_name=full_name,
            qualification=qualification,
            dob=dob
        )
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

# Admin Routes
@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    subjects = Subject.query.all()
    return render_template('admin/dashboard.html', subjects=subjects)

@app.route('/admin/subject/new', methods=['GET', 'POST'])
def new_subject():
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        
        subject = Subject(name=name, description=description)
        db.session.add(subject)
        db.session.commit()
        
        flash('Subject created successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    return render_template('admin/new_subject.html')

@app.route('/admin/subject/<int:subject_id>/edit', methods=['GET', 'POST'])
def edit_subject(subject_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    subject = Subject.query.get_or_404(subject_id)
    
    if request.method == 'POST':
        subject.name = request.form['name']
        subject.description = request.form['description']
        db.session.commit()
        
        flash('Subject updated successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    return render_template('admin/edit_subject.html', subject=subject)

@app.route('/admin/subject/<int:subject_id>/delete')
def delete_subject(subject_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    subject = Subject.query.get_or_404(subject_id)
    db.session.delete(subject)
    db.session.commit()
    
    flash('Subject deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/chapter/new', methods=['GET', 'POST'])
def new_chapter():
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        subject_id = request.form['subject_id']
        
        chapter = Chapter(name=name, description=description, subject_id=subject_id)
        db.session.add(chapter)
        db.session.commit()
        
        flash('Chapter created successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    subjects = Subject.query.all()
    return render_template('admin/new_chapter.html', subjects=subjects)

@app.route('/admin/chapter/<int:chapter_id>/edit', methods=['GET', 'POST'])
def edit_chapter(chapter_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    chapter = Chapter.query.get_or_404(chapter_id)
    
    if request.method == 'POST':
        chapter.name = request.form['name']
        chapter.description = request.form['description']
        chapter.subject_id = request.form['subject_id']
        db.session.commit()
        
        flash('Chapter updated successfully!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    subjects = Subject.query.all()
    return render_template('admin/edit_chapter.html', chapter=chapter, subjects=subjects)

@app.route('/admin/chapter/<int:chapter_id>/delete')
def delete_chapter(chapter_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    chapter = Chapter.query.get_or_404(chapter_id)
    db.session.delete(chapter)
    db.session.commit()
    
    flash('Chapter deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/quiz')
def quiz_management():
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    quizzes = Quiz.query.all()
    return render_template('admin/quiz_management.html', quizzes=quizzes)

@app.route('/admin/quiz/new', methods=['GET', 'POST'])
def new_quiz():
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        chapter_id = request.form['chapter_id']
        date_of_quiz = datetime.strptime(request.form['date_of_quiz'], '%Y-%m-%d').date()
        time_duration = request.form['time_duration']
        remarks = request.form['remarks']
        
        quiz = Quiz(
            chapter_id=chapter_id,
            date_of_quiz=date_of_quiz,
            time_duration=time_duration,
            remarks=remarks
        )
        db.session.add(quiz)
        db.session.commit()
        
        flash('Quiz created successfully!', 'success')
        return redirect(url_for('quiz_management'))
    
    chapters = Chapter.query.all()
    return render_template('admin/new_quiz.html', chapters=chapters)

@app.route('/admin/quiz/<int:quiz_id>/edit', methods=['GET', 'POST'])
def edit_quiz(quiz_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    
    if request.method == 'POST':
        quiz.chapter_id = request.form['chapter_id']
        quiz.date_of_quiz = datetime.strptime(request.form['date_of_quiz'], '%Y-%m-%d').date()
        quiz.time_duration = request.form['time_duration']
        quiz.remarks = request.form['remarks']
        db.session.commit()
        
        flash('Quiz updated successfully!', 'success')
        return redirect(url_for('quiz_management'))
    
    chapters = Chapter.query.all()
    return render_template('admin/edit_quiz.html', quiz=quiz, chapters=chapters)

@app.route('/admin/quiz/<int:quiz_id>/delete')
def delete_quiz(quiz_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    db.session.delete(quiz)
    db.session.commit()
    
    flash('Quiz deleted successfully!', 'success')
    return redirect(url_for('quiz_management'))

@app.route('/admin/quiz/<int:quiz_id>/questions')
def quiz_questions(quiz_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    questions = Question.query.filter_by(quiz_id=quiz_id).all()
    return render_template('admin/quiz_questions.html', quiz=quiz, questions=questions)

@app.route('/admin/question/new/<int:quiz_id>', methods=['GET', 'POST'])
def new_question(quiz_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    
    if request.method == 'POST':
        question_statement = request.form['question_statement']
        option1 = request.form['option1']
        option2 = request.form['option2']
        option3 = request.form['option3']
        option4 = request.form['option4']
        correct_option = int(request.form['correct_option'])
        
        question = Question(
            quiz_id=quiz_id,
            question_statement=question_statement,
            option1=option1,
            option2=option2,
            option3=option3,
            option4=option4,
            correct_option=correct_option
        )
        db.session.add(question)
        db.session.commit()
        
        flash('Question added successfully!', 'success')
        return redirect(url_for('quiz_questions', quiz_id=quiz_id))
    
    return render_template('admin/new_question.html', quiz=quiz)

@app.route('/admin/question/<int:question_id>/edit', methods=['GET', 'POST'])
def edit_question(question_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    question = Question.query.get_or_404(question_id)
    
    if request.method == 'POST':
        question.question_statement = request.form['question_statement']
        question.option1 = request.form['option1']
        question.option2 = request.form['option2']
        question.option3 = request.form['option3']
        question.option4 = request.form['option4']
        question.correct_option = int(request.form['correct_option'])
        db.session.commit()
        
        flash('Question updated successfully!', 'success')
        return redirect(url_for('quiz_questions', quiz_id=question.quiz_id))
    
    return render_template('admin/edit_question.html', question=question)

@app.route('/admin/question/<int:question_id>/delete')
def delete_question(question_id):
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    question = Question.query.get_or_404(question_id)
    quiz_id = question.quiz_id
    db.session.delete(question)
    db.session.commit()
    
    flash('Question deleted successfully!', 'success')
    return redirect(url_for('quiz_questions', quiz_id=quiz_id))

@app.route('/admin/summary')
def admin_summary():
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    # Get summary data
    total_users = User.query.filter_by(is_admin=False).count()
    total_subjects = Subject.query.count()
    total_quizzes = Quiz.query.count()
    total_questions = Question.query.count()
    
    # Get subject-wise data for charts
    subjects = Subject.query.all()
    subject_data = []
    for subject in subjects:
        quiz_count = Quiz.query.join(Chapter).filter(Chapter.subject_id == subject.id).count()
        subject_data.append({
            'name': subject.name,
            'quiz_count': quiz_count
        })
    
    return render_template('admin/summary.html', 
                         total_users=total_users,
                         total_subjects=total_subjects,
                         total_quizzes=total_quizzes,
                         total_questions=total_questions,
                         subject_data=subject_data)

# User Routes
@app.route('/user/dashboard')
def user_dashboard():
    if not session.get('user_id') or session.get('is_admin'):
        return redirect(url_for('login'))
    
    # Get upcoming quizzes
    upcoming_quizzes = Quiz.query.filter(Quiz.date_of_quiz >= datetime.now().date()).all()
    
    # Get user's attempted quizzes
    user_scores = Score.query.filter_by(user_id=session['user_id']).all()
    attempted_quiz_ids = [score.quiz_id for score in user_scores]
    
    return render_template('user/dashboard.html', 
                         upcoming_quizzes=upcoming_quizzes,
                         attempted_quiz_ids=attempted_quiz_ids)

@app.route('/user/quiz/<int:quiz_id>/view')
def view_quiz(quiz_id):
    if not session.get('user_id') or session.get('is_admin'):
        return redirect(url_for('login'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    return render_template('user/view_quiz.html', quiz=quiz)

@app.route('/user/quiz/<int:quiz_id>/start')
def start_quiz(quiz_id):
    if not session.get('user_id') or session.get('is_admin'):
        return redirect(url_for('login'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    questions = Question.query.filter_by(quiz_id=quiz_id).all()
    
    if not questions:
        flash('No questions available for this quiz', 'error')
        return redirect(url_for('user_dashboard'))
    
    return render_template('user/start_quiz.html', quiz=quiz, questions=questions)

@app.route('/user/quiz/<int:quiz_id>/submit', methods=['POST'])
def submit_quiz(quiz_id):
    if not session.get('user_id') or session.get('is_admin'):
        return redirect(url_for('login'))
    
    quiz = Quiz.query.get_or_404(quiz_id)
    questions = Question.query.filter_by(quiz_id=quiz_id).all()
    
    score = 0
    total_questions = len(questions)
    
    for question in questions:
        answer_key = f'question_{question.id}'
        if answer_key in request.form:
            user_answer = int(request.form[answer_key])
            if user_answer == question.correct_option:
                score += 1
    
    # Save score
    score_record = Score(
        quiz_id=quiz_id,
        user_id=session['user_id'],
        total_scored=score,
        total_questions=total_questions
    )
    db.session.add(score_record)
    db.session.commit()
    
    flash(f'Quiz completed! Your score: {score}/{total_questions}', 'success')
    return redirect(url_for('user_scores'))

@app.route('/user/scores')
def user_scores():
    if not session.get('user_id') or session.get('is_admin'):
        return redirect(url_for('login'))
    
    scores = Score.query.filter_by(user_id=session['user_id']).all()
    return render_template('user/scores.html', scores=scores)

@app.route('/user/summary')
def user_summary():
    if not session.get('user_id') or session.get('is_admin'):
        return redirect(url_for('login'))
    
    # Get user's quiz statistics
    user_scores = Score.query.filter_by(user_id=session['user_id']).all()
    total_attempts = len(user_scores)
    total_score = sum(score.total_scored for score in user_scores)
    total_possible = sum(score.total_questions for score in user_scores)
    average_score = (total_score / total_possible * 100) if total_possible > 0 else 0
    
    return render_template('user/summary.html', 
                         total_attempts=total_attempts,
                         total_score=total_score,
                         total_possible=total_possible,
                         average_score=average_score)

# API Routes
@app.route('/api/subjects')
def api_subjects():
    subjects = Subject.query.all()
    return jsonify([{
        'id': subject.id,
        'name': subject.name,
        'description': subject.description
    } for subject in subjects])

@app.route('/api/chapters/<int:subject_id>')
def api_chapters(subject_id):
    chapters = Chapter.query.filter_by(subject_id=subject_id).all()
    return jsonify([{
        'id': chapter.id,
        'name': chapter.name,
        'description': chapter.description
    } for chapter in chapters])

@app.route('/api/quizzes/<int:chapter_id>')
def api_quizzes(chapter_id):
    quizzes = Quiz.query.filter_by(chapter_id=chapter_id).all()
    return jsonify([{
        'id': quiz.id,
        'date_of_quiz': quiz.date_of_quiz.strftime('%Y-%m-%d'),
        'time_duration': quiz.time_duration,
        'remarks': quiz.remarks
    } for quiz in quizzes])

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=3000) 