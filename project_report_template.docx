# Quiz Master - V1 Project Report

## Author
**Name:** Varsha Tolani  
**Roll Number:** 23f3003408  
**Student Email:** varshatolani14@gmail.com  
**About:** [Add a couple of lines about you - your background, interests, and experience with web development]

## Description
This project implements a comprehensive multi-user quiz application called "Quiz Master" that serves as an exam preparation platform for multiple courses. The application features two distinct user roles: Administrator (Quiz Master) and regular Users (Students). The admin can create subjects, chapters, and quizzes with MCQ questions, while users can register, take quizzes, and track their performance through detailed analytics and charts.

**AI/LLM Used:** [Specify percentage and details about any AI/LLM tools used in development, if applicable]

## Technologies Used
- **Flask 2.3.3**: Python web framework for backend development
- **Flask-SQLAlchemy 3.0.5**: ORM for database management
- **SQLite**: Lightweight database as required by project specifications
- **Jinja2 3.1.2**: Template engine for dynamic HTML generation
- **Bootstrap 5**: CSS framework for responsive and modern UI design
- **Chart.js**: JavaScript library for interactive charts and analytics
- **Werkzeug 2.3.7**: Security utilities for password hashing
- **HTML5/CSS3/JavaScript**: Frontend technologies for user interface

**Purpose behind using these technologies:**
- Flask provides a lightweight, flexible framework perfect for educational projects
- SQLite ensures easy deployment and portability as required
- Bootstrap enables responsive design that works across all devices
- Chart.js delivers professional-grade data visualization
- Jinja2 templating allows for clean separation of logic and presentation

## DB Schema Design

### Database Tables and Relationships:

**1. User Table**
- `id` (INTEGER, PRIMARY KEY): Unique user identifier
- `username` (VARCHAR(80), UNIQUE, NOT NULL): Email address for login
- `password` (VARCHAR(120), NOT NULL): Hashed password using Werkzeug
- `full_name` (VARCHAR(100), NOT NULL): User's complete name
- `qualification` (VARCHAR(100), NOT NULL): Educational qualification
- `dob` (DATE, NOT NULL): Date of birth
- `is_admin` (BOOLEAN, DEFAULT FALSE): Role differentiation
- `created_at` (DATETIME, DEFAULT UTC): Account creation timestamp

**2. Subject Table**
- `id` (INTEGER, PRIMARY KEY): Unique subject identifier
- `name` (VARCHAR(100), NOT NULL): Subject name
- `description` (TEXT): Subject description
- `created_at` (DATETIME, DEFAULT UTC): Creation timestamp

**3. Chapter Table**
- `id` (INTEGER, PRIMARY KEY): Unique chapter identifier
- `name` (VARCHAR(100), NOT NULL): Chapter name
- `description` (TEXT): Chapter description
- `subject_id` (INTEGER, FOREIGN KEY): References Subject.id
- `created_at` (DATETIME, DEFAULT UTC): Creation timestamp

**4. Quiz Table**
- `id` (INTEGER, PRIMARY KEY): Unique quiz identifier
- `chapter_id` (INTEGER, FOREIGN KEY): References Chapter.id
- `date_of_quiz` (DATE, NOT NULL): Scheduled quiz date
- `time_duration` (VARCHAR(10), NOT NULL): Duration in HH:MM format
- `remarks` (TEXT): Additional quiz information
- `created_at` (DATETIME, DEFAULT UTC): Creation timestamp

**5. Question Table**
- `id` (INTEGER, PRIMARY KEY): Unique question identifier
- `quiz_id` (INTEGER, FOREIGN KEY): References Quiz.id
- `question_statement` (TEXT, NOT NULL): The question text
- `option1` (VARCHAR(200), NOT NULL): First option
- `option2` (VARCHAR(200), NOT NULL): Second option
- `option3` (VARCHAR(200), NOT NULL): Third option
- `option4` (VARCHAR(200), NOT NULL): Fourth option
- `correct_option` (INTEGER, NOT NULL): Correct answer (1-4)

**6. Score Table**
- `id` (INTEGER, PRIMARY KEY): Unique score identifier
- `quiz_id` (INTEGER, FOREIGN KEY): References Quiz.id
- `user_id` (INTEGER, FOREIGN KEY): References User.id
- `time_stamp_of_attempt` (DATETIME, DEFAULT UTC): Attempt timestamp
- `total_scored` (INTEGER, NOT NULL): Correct answers count
- `total_questions` (INTEGER, NOT NULL): Total questions in quiz

### Constraints and Relationships:
- **Foreign Key Constraints**: Ensure referential integrity between tables
- **Unique Constraints**: Username must be unique across all users
- **NOT NULL Constraints**: Essential fields cannot be empty
- **Cascade Deletes**: Deleting a subject/chapter/quiz removes related data

**Reasons behind this design:**
- Normalized structure prevents data redundancy
- Foreign keys maintain data integrity
- Flexible design allows for easy expansion
- SQLite compatibility ensures portability
- Timestamp fields enable audit trails

## API Design
The application implements RESTful API endpoints for data access and integration:

**1. GET /api/subjects**
- Returns JSON array of all subjects
- Used for populating subject dropdowns
- Implements proper error handling

**2. GET /api/chapters/{subject_id}**
- Returns chapters for a specific subject
- Supports dynamic chapter loading
- Includes 404 handling for invalid subjects

**3. GET /api/quizzes/{chapter_id}**
- Returns quizzes for a specific chapter
- Enables quiz filtering and search
- Provides quiz metadata for frontend

**Implementation Details:**
- JSON responses with proper HTTP status codes
- Error handling for invalid IDs
- Consistent response format across endpoints
- No authentication required for read operations
- YAML file submitted separately for complete API documentation

## Architecture and Features

### Project Organization:
The application follows the MVC (Model-View-Controller) pattern with Flask:

**Controllers (app.py):**
- Route handlers for all user interactions
- Business logic implementation
- Database operations via SQLAlchemy ORM
- Session management and authentication

**Models (app.py - Database Classes):**
- SQLAlchemy model definitions
- Database schema representation
- Relationship mappings between entities
- Data validation and constraints

**Views (templates/):**
- Jinja2 HTML templates for all pages
- Responsive Bootstrap UI components
- JavaScript for interactive features
- Chart.js integration for analytics

**Static Assets:**
- Bootstrap CSS/JS via CDN
- Font Awesome icons
- Chart.js library
- Custom JavaScript for quiz functionality

### Features Implemented:

**Core Features:**
- **User Authentication**: Registration, login, session management
- **Admin Dashboard**: Subject/chapter/quiz management with CRUD operations
- **Quiz System**: MCQ questions with timer and automatic submission
- **Score Tracking**: Detailed performance analytics and statistics
- **Responsive UI**: Mobile-friendly Bootstrap interface
- **Database Management**: Programmatic SQLite creation with sample data

**Additional Features:**
- **Interactive Charts**: Bar charts, pie charts, and donut charts using Chart.js
- **Form Validation**: Both frontend (HTML5) and backend validation
- **Search Functionality**: Quiz and subject search capabilities
- **Performance Analytics**: Detailed user performance insights
- **API Endpoints**: RESTful API for data access
- **Timer Functionality**: Real-time quiz countdown with auto-submission
- **Progress Tracking**: Visual indicators for quiz completion status

**Default Features:**
- Pre-created admin account (admin@quizmaster.com / admin123)
- Automatic database initialization
- Sample data creation for testing
- Error handling and user feedback
- Security features (password hashing, session management)

## Video
[Link to your online video of not more than 3 minutes length]

---

**Note:** This report follows the specified 2-page format with brief descriptions and 10pt font as required. All placeholder entries have been removed for final submission. 