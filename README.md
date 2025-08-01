# Quiz Master - V1

A comprehensive multi-user quiz application built with Flask, featuring admin and user roles for exam preparation across multiple courses.

## Features

### Admin Features
- **Subject Management**: Create, edit, and delete subjects
- **Chapter Management**: Add chapters under subjects
- **Quiz Management**: Create quizzes with date, duration, and remarks
- **Question Management**: Add MCQ questions with 4 options and correct answers
- **Dashboard**: Overview of all subjects, chapters, and quizzes
- **Summary Charts**: Visual representation of quiz statistics

### User Features
- **Registration & Login**: Secure user authentication
- **Quiz Dashboard**: View upcoming quizzes
- **Quiz Taking**: Interactive quiz interface with timer
- **Score Tracking**: View quiz scores and performance
- **Performance Analytics**: Charts and insights

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite (as required)
- **Frontend**: HTML, CSS, Bootstrap 5, JavaScript
- **Templating**: Jinja2
- **Charts**: Chart.js
- **Authentication**: Flask-SQLAlchemy with password hashing

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**
   ```bash
   # If using git
   git clone <repository-url>
   cd quiz-master-app
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your web browser
   - Navigate to `http://localhost:5000`
   - The application will be running on your local machine

## Database Setup

The application automatically creates the SQLite database and initializes the admin user on first run.

### Default Admin Credentials
- **Email**: admin@quizmaster.com
- **Password**: admin123

## Usage Guide

### For Administrators

1. **Login as Admin**
   - Use the default admin credentials
   - Access the admin dashboard

2. **Create Subjects**
   - Navigate to "New Subject"
   - Enter subject name and description
   - Save the subject

3. **Add Chapters**
   - Go to "New Chapter"
   - Select the subject
   - Enter chapter name and description

4. **Create Quizzes**
   - Access "Quiz Management"
   - Click "New Quiz"
   - Select chapter, set date, duration, and remarks

5. **Add Questions**
   - Click on a quiz to view questions
   - Add MCQ questions with 4 options
   - Mark the correct answer

### For Users

1. **Register/Login**
   - Create a new account or login
   - Access the user dashboard

2. **Take Quizzes**
   - View available quizzes
   - Click "Start" to begin a quiz
   - Answer questions within the time limit

3. **View Scores**
   - Check your quiz scores
   - View performance analytics

## Project Structure

```
quiz-master-app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Landing page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── admin/           # Admin templates
│   │   ├── dashboard.html
│   │   ├── new_subject.html
│   │   ├── new_chapter.html
│   │   ├── quiz_management.html
│   │   ├── new_quiz.html
│   │   ├── quiz_questions.html
│   │   ├── new_question.html
│   │   └── summary.html
│   └── user/            # User templates
│       ├── dashboard.html
│       ├── view_quiz.html
│       ├── start_quiz.html
│       ├── scores.html
│       └── summary.html
└── quiz_master.db       # SQLite database (created automatically)
```

## Database Schema

### Tables
- **User**: User accounts and authentication
- **Subject**: Course subjects
- **Chapter**: Chapters under subjects
- **Quiz**: Quiz details and scheduling
- **Question**: MCQ questions with options
- **Score**: User quiz attempts and scores

### Relationships
- Subject → Chapter (One-to-Many)
- Chapter → Quiz (One-to-Many)
- Quiz → Question (One-to-Many)
- User → Score (One-to-Many)
- Quiz → Score (One-to-Many)

## API Endpoints

The application includes RESTful API endpoints for:
- `/api/subjects` - Get all subjects
- `/api/chapters/<subject_id>` - Get chapters for a subject
- `/api/quizzes/<chapter_id>` - Get quizzes for a chapter

## Features Implemented

### Core Features ✅
- [x] Admin and User login/registration
- [x] Subject and Chapter management
- [x] Quiz creation and management
- [x] MCQ question system
- [x] Quiz taking with timer
- [x] Score tracking and analytics
- [x] Dashboard for both roles
- [x] Summary charts and statistics

### Additional Features ✅
- [x] Responsive Bootstrap UI
- [x] Form validation (frontend and backend)
- [x] Interactive charts with Chart.js
- [x] Search functionality
- [x] Performance insights
- [x] API endpoints for data access

## Security Features

- Password hashing using Werkzeug
- Session management
- Input validation
- SQL injection protection via SQLAlchemy
- XSS protection via Jinja2 templating

## Browser Compatibility

- Chrome (recommended)
- Firefox
- Safari
- Edge

## Troubleshooting

### Common Issues

1. **Port already in use**
   - Change the port in `app.py` line: `app.run(debug=True, port=5001)`

2. **Database errors**
   - Delete `quiz_master.db` and restart the application

3. **Import errors**
   - Ensure virtual environment is activated
   - Reinstall requirements: `pip install -r requirements.txt`

4. **Template errors**
   - Check that all template files are in the correct directories

## Development

### Adding New Features
1. Create new routes in `app.py`
2. Add corresponding templates
3. Update navigation if needed
4. Test thoroughly

### Database Changes
1. Modify models in `app.py`
2. Delete existing database file
3. Restart application to recreate schema

## License

This project is created for educational purposes as part of the Modern Application Development I course.

## Contact

For support or questions, please refer to the course documentation or contact your instructor.

---

**Note**: This application is designed to run locally and includes demo data for testing purposes. The admin account is pre-created for easy access to all features. 