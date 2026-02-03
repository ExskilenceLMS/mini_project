import pytest
from app import db, User

# Sample data constants
SAMPLE_USERS = [
    {
        'username': 'alice_wonder',
        'email': 'alice.wonder@example.com',
        'password': 'AlicePass123!',
        'confirm_password': 'AlicePass123!'
    },
    {
        'username': 'bob_builder',
        'email': 'bob.builder@example.com',
        'password': 'BobSecure456@',
        'confirm_password': 'BobSecure456@'
    },
    {
        'username': 'charlie_brown',
        'email': 'charlie.brown@example.com',
        'password': 'Charlie789#',
        'confirm_password': 'Charlie789#'
    }
]

def test_signup_page_loads(client):
    """Test that signup page loads successfully"""
    response = client.get('/signup')
    assert response.status_code == 200
    assert b'Sign Up' in response.data

def test_login_page_loads(client):
    """Test that login page loads successfully"""
    response = client.get('/login')
    assert response.status_code == 200
    assert b'Login' in response.data

def test_signup_success(client):
    """Test successful user signup with sample data"""
    user_data = SAMPLE_USERS[0]
    response = client.post('/signup', data=user_data, follow_redirects=True)
    
    assert response.status_code == 200
    assert b'Account created successfully' in response.data
    
    # Verify user was created in database
    with client.application.app_context():
        user = User.query.filter_by(username=user_data['username']).first()
        assert user is not None
        assert user.email == user_data['email']
        assert user.check_password(user_data['password'])

def test_signup_multiple_users(client):
    """Test signing up multiple users with sample data"""
    for user_data in SAMPLE_USERS:
        response = client.post('/signup', data=user_data, follow_redirects=True)
        assert response.status_code == 200
        
        # Verify each user was created
        with client.application.app_context():
            user = User.query.filter_by(username=user_data['username']).first()
            assert user is not None
            assert user.email == user_data['email']

def test_signup_duplicate_username(client, test_user):
    """Test signup with duplicate username"""
    response = client.post('/signup', data={
        'username': 'testuser',
        'email': 'different@example.com',
        'password': 'password123',
        'confirm_password': 'password123'
    })
    
    assert b'Username already exists' in response.data

def test_signup_duplicate_email(client, test_user):
    """Test signup with duplicate email"""
    response = client.post('/signup', data={
        'username': 'differentuser',
        'email': 'test@example.com',
        'password': 'password123',
        'confirm_password': 'password123'
    })
    
    assert b'Email already exists' in response.data

def test_signup_password_mismatch(client):
    """Test signup with mismatched passwords"""
    response = client.post('/signup', data={
        'username': 'newuser',
        'email': 'newuser@example.com',
        'password': 'password123',
        'confirm_password': 'differentpass'
    })
    
    assert b'Passwords do not match' in response.data

def test_signup_short_password(client):
    """Test signup with password too short"""
    response = client.post('/signup', data={
        'username': 'newuser',
        'email': 'newuser@example.com',
        'password': '12345',
        'confirm_password': '12345'
    })
    
    assert b'Password must be at least 6 characters long' in response.data

def test_signup_missing_fields(client):
    """Test signup with missing fields"""
    response = client.post('/signup', data={
        'username': '',
        'email': '',
        'password': '',
        'confirm_password': ''
    })
    
    assert b'Please fill in all fields' in response.data

def test_login_success(client, test_user):
    """Test successful login"""
    response = client.post('/login', data={
        'username': 'testuser',
        'password': 'testpass123'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b'Login successful' in response.data
    assert b'Welcome' in response.data

def test_login_multiple_users(client, sample_users):
    """Test login with multiple sample users"""
    for user_info in sample_users:
        # First logout if logged in
        client.get('/logout')
        
        response = client.post('/login', data={
            'username': user_info['username'],
            'password': user_info['password']
        }, follow_redirects=True)
        
        assert response.status_code == 200
        assert b'Login successful' in response.data
        assert user_info['username'].encode() in response.data

def test_login_invalid_username(client):
    """Test login with invalid username"""
    response = client.post('/login', data={
        'username': 'nonexistent',
        'password': 'password123'
    })
    
    assert b'Invalid username or password' in response.data

def test_login_invalid_password(client, test_user):
    """Test login with invalid password"""
    response = client.post('/login', data={
        'username': 'testuser',
        'password': 'wrongpassword'
    })
    
    assert b'Invalid username or password' in response.data

def test_login_missing_fields(client):
    """Test login with missing fields"""
    response = client.post('/login', data={
        'username': '',
        'password': ''
    })
    
    assert b'Please fill in all fields' in response.data

def test_dashboard_requires_login(client):
    """Test that dashboard requires login"""
    response = client.get('/dashboard', follow_redirects=True)
    assert response.status_code == 200
    assert b'Please login to access the dashboard' in response.data
    assert b'Login' in response.data

def test_dashboard_access(client, test_user):
    """Test accessing dashboard after login"""
    # Login first
    client.post('/login', data={
        'username': 'testuser',
        'password': 'testpass123'
    })
    
    # Access dashboard
    response = client.get('/dashboard')
    assert response.status_code == 200
    assert b'Welcome' in response.data
    assert b'testuser' in response.data

def test_logout(client, test_user):
    """Test logout functionality"""
    # Login first
    client.post('/login', data={
        'username': 'testuser',
        'password': 'testpass123'
    })
    
    # Logout
    response = client.get('/logout', follow_redirects=True)
    assert response.status_code == 200
    assert b'You have been logged out' in response.data
    
    # Try to access dashboard (should redirect to login)
    response = client.get('/dashboard', follow_redirects=True)
    assert b'Please login to access the dashboard' in response.data

def test_index_redirects_to_login_when_not_logged_in(client):
    """Test that index redirects to login when not logged in"""
    response = client.get('/', follow_redirects=True)
    assert response.status_code == 200
    assert b'Login' in response.data

def test_index_redirects_to_dashboard_when_logged_in(client, test_user):
    """Test that index redirects to dashboard when logged in"""
    # Login first
    client.post('/login', data={
        'username': 'testuser',
        'password': 'testpass123'
    })
    
    # Access index
    response = client.get('/', follow_redirects=True)
    assert response.status_code == 200
    assert b'Welcome' in response.data

def test_signup_with_various_password_formats(client, sample_user_data):
    """Test signup with various password formats"""
    # Test with valid password containing special characters
    valid_data = sample_user_data['valid_user']
    response = client.post('/signup', data=valid_data, follow_redirects=True)
    assert response.status_code == 200
    assert b'Account created successfully' in response.data
    
    # Test with short password
    short_data = sample_user_data['short_password']
    response = client.post('/signup', data=short_data)
    assert b'Password must be at least 6 characters long' in response.data
    
    # Test with mismatched passwords
    mismatch_data = sample_user_data['mismatch_password']
    response = client.post('/signup', data=mismatch_data)
    assert b'Passwords do not match' in response.data

def test_signup_with_special_characters_username(client, sample_user_data):
    """Test signup with username containing special characters"""
    special_data = sample_user_data['special_chars_username']
    response = client.post('/signup', data=special_data, follow_redirects=True)
    assert response.status_code == 200
    assert b'Account created successfully' in response.data
    
    # Verify user was created
    with client.application.app_context():
        user = User.query.filter_by(username=special_data['username']).first()
        assert user is not None

