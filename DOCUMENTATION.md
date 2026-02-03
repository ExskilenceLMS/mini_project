# Flask Mini Project - Complete Documentation

## Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Technology Stack](#technology-stack)
4. [Project Structure](#project-structure)
5. [Installation & Setup](#installation--setup)
6. [Configuration](#configuration)
7. [Database Schema](#database-schema)
8. [API Routes](#api-routes)
9. [Frontend Components](#frontend-components)
10. [Authentication Flow](#authentication-flow)
11. [Testing](#testing)
12. [Deployment](#deployment)
13. [Troubleshooting](#troubleshooting)
14. [Future Enhancements](#future-enhancements)

---

## Project Overview

This Flask Mini Project is a web application that provides user authentication functionality including registration (signup), login, and a protected dashboard. The application demonstrates a complete CRUD workflow with secure password handling, session management, and comprehensive testing.

### Key Features

- **User Registration**: Secure signup with validation
- **User Authentication**: Login with session management
- **Protected Dashboard**: User-specific dashboard page
- **Password Security**: Bcrypt-based password hashing
- **Form Validation**: Client-side and server-side validation
- **Flash Messages**: User feedback system
- **Responsive Design**: Mobile-friendly UI
- **Comprehensive Testing**: Pytest test suite with sample data

---

## Architecture

### Application Architecture

```
┌─────────────────┐
│   Web Browser   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Flask App     │
│   (app.py)      │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌────────┐ ┌──────────┐
│ Routes │ │  Models │
└────┬───┘ └────┬─────┘
     │          │
     │          ▼
     │    ┌──────────┐
     │    │   MySQL  │
     │    │ Database │
     │    └──────────┘
     │
     ▼
┌─────────────┐
│  Templates  │
│  (HTML)     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Static Files│
│ (CSS, JS)   │
└─────────────┘
```

### Request Flow

1. **User Request** → Flask receives HTTP request
2. **Route Handler** → Matches URL to route function
3. **Business Logic** → Processes request (validation, authentication)
4. **Database Operation** → Queries/updates MySQL database
5. **Response** → Renders template with data
6. **Client** → Browser displays HTML/CSS/JS

---

## Technology Stack

### Backend
- **Python 3.8+**: Programming language
- **Flask 3.0.0**: Web framework
- **Flask-SQLAlchemy 3.1.1**: ORM for database operations
- **PyMySQL 1.1.0**: MySQL database connector
- **Werkzeug 3.0.1**: WSGI utilities, password hashing
- **python-dotenv 1.0.0**: Environment variable management

### Frontend
- **HTML5**: Markup language
- **CSS3**: Styling with modern features (Flexbox, Grid, Animations)
- **JavaScript (ES6+)**: Client-side validation and interactivity

### Database
- **MySQL**: Relational database management system

### Testing
- **pytest 7.4.3**: Testing framework
- **pytest-flask 1.3.0**: Flask testing utilities
- **pytest-cov 4.1.0**: Code coverage reporting

---

## Project Structure

```
mini_project/
│
├── app.py                      # Main Flask application file
├── config.py                   # Application configuration
├── requirements.txt            # Python dependencies
├── pytest.ini                  # Pytest configuration
├── .env.example                # Environment variables template
├── README.md                   # Quick start guide
├── DOCUMENTATION.md            # This comprehensive documentation
│
├── templates/                  # Jinja2 HTML templates
│   ├── base.html              # Base template with common layout
│   ├── login.html             # Login page template
│   ├── signup.html            # Registration page template
│   └── dashboard.html         # Dashboard page template
│
├── static/                     # Static files
│   ├── css/
│   │   └── style.css          # Main stylesheet
│   └── js/
│       └── main.js            # JavaScript for validation & interactivity
│
└── tests/                      # Test suite
    ├── __init__.py            # Package initialization
    ├── conftest.py            # Pytest fixtures and configuration
    ├── test_auth.py           # Authentication route tests
    └── test_user_model.py     # User model tests
```

---

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- MySQL Server 5.7+ or 8.0+
- pip (Python package manager)
- Git (optional, for version control)

### Step 1: Clone or Download Project

```bash
# If using Git
git clone <repository-url>
cd mini_project

# Or download and extract the project folder
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: MySQL Database Setup

1. **Start MySQL Server**

```bash
# Windows (if MySQL is installed as service, it should auto-start)
# Or use MySQL Workbench/Command Line

# Linux
sudo systemctl start mysql

# Mac
brew services start mysql
```

2. **Create Database**

```sql
-- Login to MySQL
mysql -u root -p

-- Create database
CREATE DATABASE flask_mini_project CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create user (optional, for better security)
CREATE USER 'flask_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON flask_mini_project.* TO 'flask_user'@'localhost';
FLUSH PRIVILEGES;

-- Exit MySQL
EXIT;
```

### Step 5: Configure Environment Variables

1. **Copy environment template**

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

2. **Edit `.env` file**

```env
SECRET_KEY=your-super-secret-key-change-this-in-production
DATABASE_URI=mysql+pymysql://username:password@localhost/flask_mini_project
```

**Important**: 
- Replace `username` with your MySQL username
- Replace `password` with your MySQL password
- Replace `your-super-secret-key-change-this-in-production` with a random secret key

**Generate Secret Key**:
```python
import secrets
print(secrets.token_hex(32))
```

### Step 6: Initialize Database

The database tables are automatically created when you first run the application. However, you can also create them manually:

```python
from app import app, db

with app.app_context():
    db.create_all()
    print("Database tables created successfully!")
```

### Step 7: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

---

## Configuration

### Configuration File (`config.py`)

The application uses a configuration class that loads settings from environment variables:

```python
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URI') or 'mysql+pymysql://...'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False
```

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Flask secret key for session encryption | `dev-secret-key-change-in-production` |
| `DATABASE_URI` | MySQL connection string | `mysql+pymysql://root:password@localhost/flask_mini_project` |

### Database URI Format

```
mysql+pymysql://[username]:[password]@[host]:[port]/[database_name]
```

**Examples**:
- Local: `mysql+pymysql://root:password@localhost/flask_mini_project`
- Remote: `mysql+pymysql://user:pass@192.168.1.100:3306/flask_mini_project`
- With port: `mysql+pymysql://user:pass@localhost:3307/flask_mini_project`

---

## Database Schema

### User Table

The application uses a single `User` table to store user information.

#### Table: `user`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTO_INCREMENT | Unique user identifier |
| `username` | VARCHAR(80) | UNIQUE, NOT NULL | User's chosen username |
| `email` | VARCHAR(120) | UNIQUE, NOT NULL | User's email address |
| `password_hash` | VARCHAR(255) | NOT NULL | Hashed password (pbkdf2) |

#### SQL Schema

```sql
CREATE TABLE user (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
);
```

#### Model Definition

```python
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
```

---

## API Routes

### Route Summary

| Method | Route | Handler | Description | Auth Required |
|--------|-------|---------|-------------|---------------|
| GET | `/` | `index()` | Redirects to login or dashboard | No |
| GET/POST | `/login` | `login()` | User login page | No |
| GET/POST | `/signup` | `signup()` | User registration page | No |
| GET | `/dashboard` | `dashboard()` | User dashboard | Yes |
| GET | `/logout` | `logout()` | User logout | No |

### Route Details

#### 1. Index Route (`/`)

**Purpose**: Root route that redirects based on authentication status

**Behavior**:
- If user is logged in → Redirects to `/dashboard`
- If user is not logged in → Redirects to `/login`

**Code**:
```python
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))
```

---

#### 2. Login Route (`/login`)

**Methods**: `GET`, `POST`

**Purpose**: Handle user authentication

**GET Request**:
- Displays login form
- If already logged in, redirects to dashboard

**POST Request**:
- Validates username and password
- Creates session if credentials are valid
- Redirects to dashboard on success
- Shows error message on failure

**Request Body** (POST):
```json
{
    "username": "string",
    "password": "string"
}
```

**Response**:
- Success: Redirect to `/dashboard` with success message
- Failure: Render login page with error message

**Validation Rules**:
- Username and password are required
- Username must exist in database
- Password must match stored hash

**Code**:
```python
@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Validation and authentication logic
        # ...
    
    return render_template('login.html')
```

---

#### 3. Signup Route (`/signup`)

**Methods**: `GET`, `POST`

**Purpose**: Handle new user registration

**GET Request**:
- Displays registration form
- If already logged in, redirects to dashboard

**POST Request**:
- Validates all form fields
- Checks for duplicate username/email
- Creates new user account
- Redirects to login page on success

**Request Body** (POST):
```json
{
    "username": "string",
    "email": "string",
    "password": "string",
    "confirm_password": "string"
}
```

**Response**:
- Success: Redirect to `/login` with success message
- Failure: Render signup page with error message

**Validation Rules**:
- All fields are required
- Username must be unique
- Email must be unique and valid format
- Password must be at least 6 characters
- Password and confirm_password must match

**Code**:
```python
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        # Validation and user creation logic
        # ...
    
    return render_template('signup.html')
```

---

#### 4. Dashboard Route (`/dashboard`)

**Methods**: `GET`

**Purpose**: Display user-specific dashboard

**Authentication**: Required (redirects to login if not authenticated)

**Response**:
- Renders dashboard template with user information
- Displays username, email, and user ID

**Code**:
```python
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('Please login to access the dashboard', 'error')
        return redirect(url_for('login'))
    
    user = User.query.get(session['user_id'])
    return render_template('dashboard.html', user=user)
```

---

#### 5. Logout Route (`/logout`)

**Methods**: `GET`

**Purpose**: End user session

**Behavior**:
- Clears session data
- Redirects to login page
- Shows logout confirmation message

**Code**:
```python
@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('login'))
```

---

## Frontend Components

### HTML Templates

#### Base Template (`base.html`)

**Purpose**: Common layout for all pages

**Features**:
- HTML5 document structure
- Flash message display system
- CSS and JavaScript includes
- Responsive meta tags

**Template Blocks**:
- `title`: Page title
- `content`: Main page content
- `extra_css`: Additional CSS files
- `extra_js`: Additional JavaScript files

---

#### Login Template (`login.html`)

**Purpose**: User login form

**Form Fields**:
- Username (text input)
- Password (password input)

**Features**:
- Client-side validation
- Link to signup page
- Error message display

---

#### Signup Template (`signup.html`)

**Purpose**: User registration form

**Form Fields**:
- Username (text input)
- Email (email input)
- Password (password input)
- Confirm Password (password input)

**Features**:
- Real-time password matching validation
- Password strength hint
- Link to login page
- Comprehensive error messages

---

#### Dashboard Template (`dashboard.html`)

**Purpose**: User dashboard display

**Sections**:
- Header with welcome message and logout button
- User information card
- Quick actions card

**Features**:
- Displays user data (username, email, ID)
- Action buttons (placeholder for future features)
- Responsive grid layout

---

### CSS Styling (`style.css`)

#### Design System

**Color Palette**:
- Primary: `#4a90e2` (Blue)
- Secondary: `#50c878` (Green)
- Error: `#e74c3c` (Red)
- Success: `#27ae60` (Green)
- Info: `#3498db` (Blue)
- Warning: `#f39c12` (Orange)

**Typography**:
- Font Family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif
- Base text color: `#333333`
- Light text: `#666666`

**Layout**:
- Container max-width: `1200px`
- Card padding: `40px`
- Border radius: `8px` - `12px`
- Box shadows for depth

#### Key Features

1. **Responsive Design**: Mobile-first approach with media queries
2. **Animations**: Fade-in and slide-in effects
3. **Flash Messages**: Fixed position with auto-dismiss
4. **Form Styling**: Modern input fields with focus states
5. **Button Styles**: Hover effects and transitions

---

### JavaScript (`main.js`)

#### Functionality

1. **Form Validation**:
   - Real-time validation on input
   - Error message display
   - Prevents form submission with invalid data

2. **Login Form Validation**:
   - Checks for empty fields
   - Displays appropriate error messages

3. **Signup Form Validation**:
   - Username length validation (min 3 characters)
   - Email format validation
   - Password length validation (min 6 characters)
   - Password confirmation matching
   - Real-time password match checking

4. **Flash Message Handling**:
   - Auto-dismiss after 5 seconds
   - Smooth animations
   - Manual close button

#### Helper Functions

- `showError(elementId, message)`: Display error message
- `clearError(elementId)`: Clear error message
- `clearErrors(formId)`: Clear all errors in form
- `isValidEmail(email)`: Validate email format
- `showAlert(message)`: Display alert (for dashboard actions)

---

## Authentication Flow

### Registration Flow

```
1. User visits /signup
2. User fills registration form
3. JavaScript validates form client-side
4. Form submitted to server
5. Server validates:
   - All fields present
   - Username unique
   - Email unique and valid
   - Password length >= 6
   - Passwords match
6. If valid:
   - Hash password
   - Create user in database
   - Redirect to /login with success message
7. If invalid:
   - Display error message
   - Return to signup form
```

### Login Flow

```
1. User visits /login
2. User enters credentials
3. JavaScript validates form client-side
4. Form submitted to server
5. Server validates:
   - Username exists
   - Password matches hash
6. If valid:
   - Create session (store user_id, username)
   - Redirect to /dashboard
7. If invalid:
   - Display error message
   - Return to login form
```

### Session Management

**Session Storage**:
- `user_id`: Current user's database ID
- `username`: Current user's username

**Session Lifecycle**:
- Created: On successful login
- Maintained: Across requests until logout or expiration
- Destroyed: On logout or browser close

**Security**:
- Passwords never stored in session
- Session data encrypted with SECRET_KEY
- Protected routes check session before access

---

## Testing

### Test Structure

The project includes comprehensive tests organized into:

1. **Authentication Tests** (`test_auth.py`): Route and authentication logic
2. **User Model Tests** (`test_user_model.py`): Database model functionality

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_auth.py

# Run specific test
pytest tests/test_auth.py::test_login_success

# Run with coverage
pytest --cov=app --cov-report=html

# Run with detailed output
pytest -vv
```

### Test Configuration

**Test Database**: Uses SQLite in-memory database (faster, isolated)

**Fixtures**:
- `client`: Flask test client with clean database
- `test_user`: Single test user for basic tests
- `sample_users`: Multiple users with varied data
- `sample_user_data`: Sample data dictionaries

### Test Coverage

#### Authentication Tests (20+ tests)

1. **Page Loading**:
   - Signup page loads
   - Login page loads

2. **Signup Tests**:
   - Successful signup
   - Multiple user signup
   - Duplicate username
   - Duplicate email
   - Password mismatch
   - Short password
   - Missing fields
   - Special characters in username
   - Various password formats

3. **Login Tests**:
   - Successful login
   - Multiple user login
   - Invalid username
   - Invalid password
   - Missing fields

4. **Dashboard Tests**:
   - Requires authentication
   - Access after login
   - Displays user information

5. **Logout Tests**:
   - Logout functionality
   - Redirect after logout

6. **Redirect Tests**:
   - Index redirects when not logged in
   - Index redirects when logged in

#### User Model Tests (10+ tests)

1. **User Creation**:
   - Single user creation
   - Multiple user creation
   - User attributes

2. **Password Handling**:
   - Password hashing
   - Password verification
   - Multiple password formats
   - Case sensitivity

3. **Database Constraints**:
   - Unique username
   - Unique email

4. **Query Operations**:
   - Query by username
   - Query by email
   - Query by ID

### Sample Test Data

The tests use comprehensive sample data including:

- **Usernames**: Various formats (simple, with underscores, with numbers)
- **Emails**: Standard email formats
- **Passwords**: Different complexity levels, special characters
- **Edge Cases**: Short passwords, mismatched passwords, duplicate entries

---

## Deployment

### Development Deployment

**Current Setup**: Development server (not for production)

```bash
python app.py
```

**Features**:
- Debug mode enabled
- Auto-reload on code changes
- Detailed error messages

### Production Deployment

#### 1. Environment Setup

**Disable Debug Mode**:
```python
# In app.py, change:
app.run(debug=False, host='0.0.0.0', port=5000)
```

**Set Production Secret Key**:
```env
SECRET_KEY=<generate-strong-random-key>
```

#### 2. Using Gunicorn (Recommended)

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

#### 3. Using uWSGI

```bash
# Install uWSGI
pip install uwsgi

# Create uwsgi.ini
[uwsgi]
module = app:app
master = true
processes = 4
socket = 0.0.0.0:5000
chmod-socket = 666
vacuum = true
die-on-term = true

# Run
uwsgi --ini uwsgi.ini
```

#### 4. Using Docker

**Dockerfile**:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

**docker-compose.yml**:
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URI=mysql+pymysql://user:pass@db/flask_mini_project
    depends_on:
      - db
  
  db:
    image: mysql:8.0
    environment:
      - MYSQL_DATABASE=flask_mini_project
      - MYSQL_USER=user
      - MYSQL_PASSWORD=pass
      - MYSQL_ROOT_PASSWORD=rootpass
    volumes:
      - mysql_data:/var/lib/mysql

volumes:
  mysql_data:
```

#### 5. Platform-Specific Deployment

**Heroku**:
```bash
# Create Procfile
web: gunicorn app:app

# Deploy
git push heroku main
```

**AWS Elastic Beanstalk**:
- Create `.ebextensions` configuration
- Deploy via EB CLI

**DigitalOcean App Platform**:
- Connect GitHub repository
- Configure environment variables
- Deploy automatically

### Security Considerations

1. **Never commit `.env` file** - Add to `.gitignore`
2. **Use strong SECRET_KEY** - Generate random 32+ character string
3. **Enable HTTPS** - Use SSL/TLS certificates
4. **Database Security**:
   - Use strong database passwords
   - Limit database user privileges
   - Use connection encryption
5. **Session Security**:
   - Set secure session cookies
   - Use HTTP-only cookies
   - Set appropriate session timeout

---

## Troubleshooting

### Common Issues

#### 1. Database Connection Error

**Error**: `OperationalError: (2003, "Can't connect to MySQL server")`

**Solutions**:
- Verify MySQL server is running
- Check database credentials in `.env`
- Verify database exists: `SHOW DATABASES;`
- Check firewall settings
- Verify host and port are correct

#### 2. Module Not Found Error

**Error**: `ModuleNotFoundError: No module named 'flask'`

**Solutions**:
- Activate virtual environment: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
- Install dependencies: `pip install -r requirements.txt`
- Verify Python version: `python --version` (should be 3.8+)

#### 3. Port Already in Use

**Error**: `OSError: [Errno 48] Address already in use`

**Solutions**:
- Change port in `app.py`: `app.run(port=5001)`
- Kill process using port 5000
- Use different port: `flask run --port=5001`

#### 4. Table Already Exists Error

**Error**: `Table 'user' already exists`

**Solutions**:
- Drop and recreate: `db.drop_all()` then `db.create_all()`
- Use migrations (Flask-Migrate) for production
- Manually drop table in MySQL

#### 5. Session Not Persisting

**Error**: Session data lost on page refresh

**Solutions**:
- Verify SECRET_KEY is set
- Check browser cookie settings
- Ensure session is being set: `session['user_id'] = user.id`
- Check for session.clear() calls

#### 6. Password Hash Error

**Error**: `AttributeError: 'NoneType' object has no attribute 'check_password'`

**Solutions**:
- Verify user exists in database
- Check username spelling
- Verify password was set: `user.set_password(password)`

### Debug Mode

Enable debug mode for detailed error messages:

```python
app.run(debug=True)
```

**Note**: Never use debug mode in production!

### Database Debugging

**Check if tables exist**:
```python
from app import app, db
with app.app_context():
    print(db.engine.table_names())
```

**View all users**:
```python
from app import app, db, User
with app.app_context():
    users = User.query.all()
    for user in users:
        print(f"ID: {user.id}, Username: {user.username}, Email: {user.email}")
```

**Reset database**:
```python
from app import app, db
with app.app_context():
    db.drop_all()
    db.create_all()
    print("Database reset complete!")
```

---

## Future Enhancements

### Planned Features

1. **Password Reset**:
   - Email-based password reset
   - Token-based reset links
   - Password reset form

2. **Email Verification**:
   - Send verification email on signup
   - Verify email before account activation
   - Resend verification email

3. **User Profile**:
   - Edit profile information
   - Change password
   - Upload profile picture
   - Update email address

4. **Enhanced Security**:
   - Two-factor authentication (2FA)
   - Login attempt limiting
   - Account lockout after failed attempts
   - Password strength meter

5. **Dashboard Features**:
   - User activity log
   - Statistics and analytics
   - Settings panel
   - Notification system

6. **Database Migrations**:
   - Flask-Migrate integration
   - Version control for schema changes
   - Rollback capabilities

7. **API Endpoints**:
   - RESTful API for mobile apps
   - JSON responses
   - API authentication (JWT tokens)

8. **Admin Panel**:
   - User management
   - System statistics
   - Database administration

### Code Improvements

1. **Error Handling**:
   - Custom error pages (404, 500)
   - Logging system
   - Error tracking (Sentry)

2. **Code Organization**:
   - Blueprint structure
   - Separate routes into modules
   - Service layer pattern

3. **Performance**:
   - Database query optimization
   - Caching (Redis)
   - CDN for static files

4. **Testing**:
   - Integration tests
   - End-to-end tests
   - Performance tests
   - Load testing

---

## Additional Resources

### Documentation Links

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Pytest Documentation](https://docs.pytest.org/)
- [MySQL Documentation](https://dev.mysql.com/doc/)

### Learning Resources

- Flask Tutorial: Official Flask tutorial
- SQLAlchemy Tutorial: Database ORM guide
- Pytest Guide: Testing best practices

### Support

For issues or questions:
1. Check this documentation
2. Review error messages
3. Check Flask/SQLAlchemy documentation
4. Search Stack Overflow

---

## License

This project is provided as-is for educational purposes.

---

## Version History

- **v1.0.0** (Current)
  - Initial release
  - Basic authentication (login/signup)
  - Dashboard page
  - Comprehensive test suite
  - Responsive design

---

**Last Updated**: 2024
**Maintained By**: Development Team

