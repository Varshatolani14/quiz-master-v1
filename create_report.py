from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.shared import OxmlElement, qn

def create_project_report():
    # Create a new Document
    doc = Document()
    
    # Set page margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
    
    # Title
    title = doc.add_heading('Quiz Master - V1 Project Report', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Author Section
    doc.add_heading('Author', level=1)
    author_para = doc.add_paragraph()
    author_para.add_run('Name: ').bold = True
    author_para.add_run('Varsha Tolani\n')
    author_para.add_run('Roll Number: ').bold = True
    author_para.add_run('23f3003408\n')
    author_para.add_run('Student Email: ').bold = True
    author_para.add_run('varshatolani14@gmail.com\n')
    author_para.add_run('About: ').bold = True
    author_para.add_run('[Add a couple of lines about you - your background, interests, and experience with web development]')
    
    # Description Section
    doc.add_heading('Description', level=1)
    desc_para = doc.add_paragraph()
    desc_para.add_run('This project implements a comprehensive multi-user quiz application called "Quiz Master" that serves as an exam preparation platform for multiple courses. The application features two distinct user roles: Administrator (Quiz Master) and regular Users (Students). The admin can create subjects, chapters, and quizzes with MCQ questions, while users can register, take quizzes, and track their performance through detailed analytics and charts.\n\n')
    desc_para.add_run('AI/LLM Used: ').bold = True
    desc_para.add_run('[Specify percentage and details about any AI/LLM tools used in development, if applicable]')
    
    # Technologies Used Section
    doc.add_heading('Technologies Used', level=1)
    tech_para = doc.add_paragraph()
    tech_para.add_run('• Flask 2.3.3: Python web framework for backend development\n')
    tech_para.add_run('• Flask-SQLAlchemy 3.0.5: ORM for database management\n')
    tech_para.add_run('• SQLite: Lightweight database as required by project specifications\n')
    tech_para.add_run('• Jinja2 3.1.2: Template engine for dynamic HTML generation\n')
    tech_para.add_run('• Bootstrap 5: CSS framework for responsive and modern UI design\n')
    tech_para.add_run('• Chart.js: JavaScript library for interactive charts and analytics\n')
    tech_para.add_run('• Werkzeug 2.3.7: Security utilities for password hashing\n')
    tech_para.add_run('• HTML5/CSS3/JavaScript: Frontend technologies for user interface\n\n')
    
    tech_para.add_run('Purpose behind using these technologies:\n').bold = True
    tech_para.add_run('• Flask provides a lightweight, flexible framework perfect for educational projects\n')
    tech_para.add_run('• SQLite ensures easy deployment and portability as required\n')
    tech_para.add_run('• Bootstrap enables responsive design that works across all devices\n')
    tech_para.add_run('• Chart.js delivers professional-grade data visualization\n')
    tech_para.add_run('• Jinja2 templating allows for clean separation of logic and presentation')
    
    # DB Schema Design Section
    doc.add_heading('DB Schema Design', level=1)
    db_para = doc.add_paragraph()
    db_para.add_run('Database Tables and Relationships:\n\n').bold = True
    
    db_para.add_run('1. User Table\n').bold = True
    db_para.add_run('• id (INTEGER, PRIMARY KEY): Unique user identifier\n')
    db_para.add_run('• username (VARCHAR(80), UNIQUE, NOT NULL): Email address for login\n')
    db_para.add_run('• password (VARCHAR(120), NOT NULL): Hashed password using Werkzeug\n')
    db_para.add_run('• full_name (VARCHAR(100), NOT NULL): User\'s complete name\n')
    db_para.add_run('• qualification (VARCHAR(100), NOT NULL): Educational qualification\n')
    db_para.add_run('• dob (DATE, NOT NULL): Date of birth\n')
    db_para.add_run('• is_admin (BOOLEAN, DEFAULT FALSE): Role differentiation\n')
    db_para.add_run('• created_at (DATETIME, DEFAULT UTC): Account creation timestamp\n\n')
    
    db_para.add_run('2. Subject Table\n').bold = True
    db_para.add_run('• id (INTEGER, PRIMARY KEY): Unique subject identifier\n')
    db_para.add_run('• name (VARCHAR(100), NOT NULL): Subject name\n')
    db_para.add_run('• description (TEXT): Subject description\n')
    db_para.add_run('• created_at (DATETIME, DEFAULT UTC): Creation timestamp\n\n')
    
    db_para.add_run('3. Chapter Table\n').bold = True
    db_para.add_run('• id (INTEGER, PRIMARY KEY): Unique chapter identifier\n')
    db_para.add_run('• name (VARCHAR(100), NOT NULL): Chapter name\n')
    db_para.add_run('• description (TEXT): Chapter description\n')
    db_para.add_run('• subject_id (INTEGER, FOREIGN KEY): References Subject.id\n')
    db_para.add_run('• created_at (DATETIME, DEFAULT UTC): Creation timestamp\n\n')
    
    db_para.add_run('4. Quiz Table\n').bold = True
    db_para.add_run('• id (INTEGER, PRIMARY KEY): Unique quiz identifier\n')
    db_para.add_run('• chapter_id (INTEGER, FOREIGN KEY): References Chapter.id\n')
    db_para.add_run('• date_of_quiz (DATE, NOT NULL): Scheduled quiz date\n')
    db_para.add_run('• time_duration (VARCHAR(10), NOT NULL): Duration in HH:MM format\n')
    db_para.add_run('• remarks (TEXT): Additional quiz information\n')
    db_para.add_run('• created_at (DATETIME, DEFAULT UTC): Creation timestamp\n\n')
    
    db_para.add_run('5. Question Table\n').bold = True
    db_para.add_run('• id (INTEGER, PRIMARY KEY): Unique question identifier\n')
    db_para.add_run('• quiz_id (INTEGER, FOREIGN KEY): References Quiz.id\n')
    db_para.add_run('• question_statement (TEXT, NOT NULL): The question text\n')
    db_para.add_run('• option1 (VARCHAR(200), NOT NULL): First option\n')
    db_para.add_run('• option2 (VARCHAR(200), NOT NULL): Second option\n')
    db_para.add_run('• option3 (VARCHAR(200), NOT NULL): Third option\n')
    db_para.add_run('• option4 (VARCHAR(200), NOT NULL): Fourth option\n')
    db_para.add_run('• correct_option (INTEGER, NOT NULL): Correct answer (1-4)\n\n')
    
    db_para.add_run('6. Score Table\n').bold = True
    db_para.add_run('• id (INTEGER, PRIMARY KEY): Unique score identifier\n')
    db_para.add_run('• quiz_id (INTEGER, FOREIGN KEY): References Quiz.id\n')
    db_para.add_run('• user_id (INTEGER, FOREIGN KEY): References User.id\n')
    db_para.add_run('• time_stamp_of_attempt (DATETIME, DEFAULT UTC): Attempt timestamp\n')
    db_para.add_run('• total_scored (INTEGER, NOT NULL): Correct answers count\n')
    db_para.add_run('• total_questions (INTEGER, NOT NULL): Total questions in quiz\n\n')
    
    db_para.add_run('Constraints and Relationships:\n').bold = True
    db_para.add_run('• Foreign Key Constraints: Ensure referential integrity between tables\n')
    db_para.add_run('• Unique Constraints: Username must be unique across all users\n')
    db_para.add_run('• NOT NULL Constraints: Essential fields cannot be empty\n')
    db_para.add_run('• Cascade Deletes: Deleting a subject/chapter/quiz removes related data\n\n')
    
    db_para.add_run('Reasons behind this design:\n').bold = True
    db_para.add_run('• Normalized structure prevents data redundancy\n')
    db_para.add_run('• Foreign keys maintain data integrity\n')
    db_para.add_run('• Flexible design allows for easy expansion\n')
    db_para.add_run('• SQLite compatibility ensures portability\n')
    db_para.add_run('• Timestamp fields enable audit trails')
    
    # API Design Section
    doc.add_heading('API Design', level=1)
    api_para = doc.add_paragraph()
    api_para.add_run('The application implements RESTful API endpoints for data access and integration:\n\n')
    
    api_para.add_run('1. GET /api/subjects\n').bold = True
    api_para.add_run('• Returns JSON array of all subjects\n')
    api_para.add_run('• Used for populating subject dropdowns\n')
    api_para.add_run('• Implements proper error handling\n\n')
    
    api_para.add_run('2. GET /api/chapters/{subject_id}\n').bold = True
    api_para.add_run('• Returns chapters for a specific subject\n')
    api_para.add_run('• Supports dynamic chapter loading\n')
    api_para.add_run('• Includes 404 handling for invalid subjects\n\n')
    
    api_para.add_run('3. GET /api/quizzes/{chapter_id}\n').bold = True
    api_para.add_run('• Returns quizzes for a specific chapter\n')
    api_para.add_run('• Enables quiz filtering and search\n')
    api_para.add_run('• Provides quiz metadata for frontend\n\n')
    
    api_para.add_run('Implementation Details:\n').bold = True
    api_para.add_run('• JSON responses with proper HTTP status codes\n')
    api_para.add_run('• Error handling for invalid IDs\n')
    api_para.add_run('• Consistent response format across endpoints\n')
    api_para.add_run('• No authentication required for read operations\n')
    api_para.add_run('• YAML file submitted separately for complete API documentation')
    
    # Architecture and Features Section
    doc.add_heading('Architecture and Features', level=1)
    arch_para = doc.add_paragraph()
    arch_para.add_run('Project Organization:\n').bold = True
    arch_para.add_run('The application follows the MVC (Model-View-Controller) pattern with Flask:\n\n')
    
    arch_para.add_run('Controllers (app.py):\n').bold = True
    arch_para.add_run('• Route handlers for all user interactions\n')
    arch_para.add_run('• Business logic implementation\n')
    arch_para.add_run('• Database operations via SQLAlchemy ORM\n')
    arch_para.add_run('• Session management and authentication\n\n')
    
    arch_para.add_run('Models (app.py - Database Classes):\n').bold = True
    arch_para.add_run('• SQLAlchemy model definitions\n')
    arch_para.add_run('• Database schema representation\n')
    arch_para.add_run('• Relationship mappings between entities\n')
    arch_para.add_run('• Data validation and constraints\n\n')
    
    arch_para.add_run('Views (templates/):\n').bold = True
    arch_para.add_run('• Jinja2 HTML templates for all pages\n')
    arch_para.add_run('• Responsive Bootstrap UI components\n')
    arch_para.add_run('• JavaScript for interactive features\n')
    arch_para.add_run('• Chart.js integration for analytics\n\n')
    
    arch_para.add_run('Static Assets:\n').bold = True
    arch_para.add_run('• Bootstrap CSS/JS via CDN\n')
    arch_para.add_run('• Font Awesome icons\n')
    arch_para.add_run('• Chart.js library\n')
    arch_para.add_run('• Custom JavaScript for quiz functionality\n\n')
    
    arch_para.add_run('Features Implemented:\n').bold = True
    
    arch_para.add_run('Core Features:\n').bold = True
    arch_para.add_run('• User Authentication: Registration, login, session management\n')
    arch_para.add_run('• Admin Dashboard: Subject/chapter/quiz management with CRUD operations\n')
    arch_para.add_run('• Quiz System: MCQ questions with timer and automatic submission\n')
    arch_para.add_run('• Score Tracking: Detailed performance analytics and statistics\n')
    arch_para.add_run('• Responsive UI: Mobile-friendly Bootstrap interface\n')
    arch_para.add_run('• Database Management: Programmatic SQLite creation with sample data\n\n')
    
    arch_para.add_run('Additional Features:\n').bold = True
    arch_para.add_run('• Interactive Charts: Bar charts, pie charts, and donut charts using Chart.js\n')
    arch_para.add_run('• Form Validation: Both frontend (HTML5) and backend validation\n')
    arch_para.add_run('• Search Functionality: Quiz and subject search capabilities\n')
    arch_para.add_run('• Performance Analytics: Detailed user performance insights\n')
    arch_para.add_run('• API Endpoints: RESTful API for data access\n')
    arch_para.add_run('• Timer Functionality: Real-time quiz countdown with auto-submission\n')
    arch_para.add_run('• Progress Tracking: Visual indicators for quiz completion status\n\n')
    
    arch_para.add_run('Default Features:\n').bold = True
    arch_para.add_run('• Pre-created admin account (admin@quizmaster.com / admin123)\n')
    arch_para.add_run('• Automatic database initialization\n')
    arch_para.add_run('• Sample data creation for testing\n')
    arch_para.add_run('• Error handling and user feedback\n')
    arch_para.add_run('• Security features (password hashing, session management)')
    
    # Video Section
    doc.add_heading('Video', level=1)
    video_para = doc.add_paragraph()
    video_para.add_run('[Link to your online video of not more than 3 minutes length]')
    
    # Set font size to 10pt for all paragraphs
    for paragraph in doc.paragraphs:
        for run in paragraph.runs:
            run.font.size = Pt(10)
    
    # Save the document
    doc.save('Quiz_Master_V1_Project_Report.docx')
    print("Project report created successfully as 'Quiz_Master_V1_Project_Report.docx'")

if __name__ == "__main__":
    create_project_report() 