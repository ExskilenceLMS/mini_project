import pytest
from app import db, User

# Sample data for testing
SAMPLE_USER_DATA = [
    {'username': 'user1', 'email': 'user1@example.com', 'password': 'Password123!'},
    {'username': 'user2', 'email': 'user2@example.com', 'password': 'SecurePass456@'},
    {'username': 'user3', 'email': 'user3@example.com', 'password': 'MyPass789#'},
    {'username': 'test_user_4', 'email': 'testuser4@example.com', 'password': 'TestPass2024$'},
    {'username': 'admin_test', 'email': 'admin.test@example.com', 'password': 'AdminPass999%'}
]

PASSWORD_VARIANTS = [
    'SimplePass123',
    'Complex!Pass@2024#',
    'LongPasswordWithManyCharacters123!@#',
    'Short1',
    'NoNumbers!',
    '123456789',
    'SpecialChars!@#$%^&*()'
]

def test_user_creation(client):
    """Test creating a new user with sample data"""
    sample_data = SAMPLE_USER_DATA[0]
    with client.application.app_context():
        user = User(username=sample_data['username'], email=sample_data['email'])
        user.set_password(sample_data['password'])
        db.session.add(user)
        db.session.commit()
        
        assert user.id is not None
        assert user.username == sample_data['username']
        assert user.email == sample_data['email']
        assert user.password_hash != sample_data['password']  # Should be hashed

def test_user_creation_multiple_users(client):
    """Test creating multiple users with sample data"""
    with client.application.app_context():
        created_users = []
        for user_data in SAMPLE_USER_DATA:
            user = User(username=user_data['username'], email=user_data['email'])
            user.set_password(user_data['password'])
            db.session.add(user)
            created_users.append((user, user_data))
        
        db.session.commit()
        
        # Verify all users were created
        for user, user_data in created_users:
            assert user.id is not None
            assert user.username == user_data['username']
            assert user.email == user_data['email']
            assert user.check_password(user_data['password'])

def test_user_password_hashing(client):
    """Test that passwords are properly hashed with various formats"""
    with client.application.app_context():
        for password in PASSWORD_VARIANTS[:3]:  # Test first 3 variants
            user = User(username=f'test_{password[:5]}', email=f'test_{password[:5]}@example.com')
            user.set_password(password)
            
            assert user.password_hash != password
            assert user.password_hash.startswith('pbkdf2:')  # Werkzeug default
            assert len(user.password_hash) > len(password)  # Hashed should be longer

def test_user_password_check(client):
    """Test password checking functionality with sample data"""
    sample_data = SAMPLE_USER_DATA[0]
    with client.application.app_context():
        user = User(username=sample_data['username'], email=sample_data['email'])
        user.set_password(sample_data['password'])
        
        # Test correct password
        assert user.check_password(sample_data['password']) == True
        
        # Test incorrect passwords
        assert user.check_password('wrongpassword') == False
        assert user.check_password('Password123') == False  # Similar but wrong
        assert user.check_password('') == False  # Empty password
        assert user.check_password(sample_data['password'].upper()) == False  # Case sensitive

def test_user_password_check_multiple_users(client):
    """Test password checking for multiple users"""
    with client.application.app_context():
        users = []
        for user_data in SAMPLE_USER_DATA:
            user = User(username=user_data['username'], email=user_data['email'])
            user.set_password(user_data['password'])
            db.session.add(user)
            users.append((user, user_data))
        
        db.session.commit()
        
        # Verify each user's password works correctly
        for user, user_data in users:
            assert user.check_password(user_data['password']) == True
            # Verify other users' passwords don't work
            for other_user, other_data in users:
                if user != other_user:
                    assert user.check_password(other_data['password']) == False

def test_user_unique_username(client):
    """Test that usernames must be unique with sample data"""
    sample_data = SAMPLE_USER_DATA[0]
    with client.application.app_context():
        user1 = User(username=sample_data['username'], email=sample_data['email'])
        user1.set_password(sample_data['password'])
        db.session.add(user1)
        db.session.commit()
        
        # Try to create user with same username but different email
        user2 = User(username=sample_data['username'], email='different@example.com')
        user2.set_password('differentpass')
        db.session.add(user2)
        
        with pytest.raises(Exception):  # Should raise integrity error
            db.session.commit()

def test_user_unique_email(client):
    """Test that emails must be unique with sample data"""
    sample_data = SAMPLE_USER_DATA[0]
    with client.application.app_context():
        user1 = User(username=sample_data['username'], email=sample_data['email'])
        user1.set_password(sample_data['password'])
        db.session.add(user1)
        db.session.commit()
        
        # Try to create user with same email but different username
        user2 = User(username='different_username', email=sample_data['email'])
        user2.set_password('differentpass')
        db.session.add(user2)
        
        with pytest.raises(Exception):  # Should raise integrity error
            db.session.commit()

def test_user_query_by_username(client):
    """Test querying users by username with sample data"""
    with client.application.app_context():
        # Create multiple users
        for user_data in SAMPLE_USER_DATA:
            user = User(username=user_data['username'], email=user_data['email'])
            user.set_password(user_data['password'])
            db.session.add(user)
        db.session.commit()
        
        # Query each user
        for user_data in SAMPLE_USER_DATA:
            found_user = User.query.filter_by(username=user_data['username']).first()
            assert found_user is not None
            assert found_user.username == user_data['username']
            assert found_user.email == user_data['email']

def test_user_query_by_email(client):
    """Test querying users by email with sample data"""
    with client.application.app_context():
        # Create multiple users
        for user_data in SAMPLE_USER_DATA:
            user = User(username=user_data['username'], email=user_data['email'])
            user.set_password(user_data['password'])
            db.session.add(user)
        db.session.commit()
        
        # Query each user by email
        for user_data in SAMPLE_USER_DATA:
            found_user = User.query.filter_by(email=user_data['email']).first()
            assert found_user is not None
            assert found_user.username == user_data['username']
            assert found_user.email == user_data['email']

def test_user_get_by_id(client):
    """Test retrieving user by ID with sample data"""
    with client.application.app_context():
        # Create a user
        user_data = SAMPLE_USER_DATA[0]
        user = User(username=user_data['username'], email=user_data['email'])
        user.set_password(user_data['password'])
        db.session.add(user)
        db.session.commit()
        
        user_id = user.id
        
        # Retrieve by ID
        retrieved_user = User.query.get(user_id)
        assert retrieved_user is not None
        assert retrieved_user.username == user_data['username']
        assert retrieved_user.email == user_data['email']

