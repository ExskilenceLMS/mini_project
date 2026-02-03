import pytest
from app import app, db, User
from config import Config

class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

@pytest.fixture
def client():
    app.config.from_object(TestConfig)
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()

# Sample user data fixtures
@pytest.fixture
def test_user(client):
    """Create a test user for testing"""
    with app.app_context():
        user = User(username='testuser', email='test@example.com')
        user.set_password('testpass123')
        db.session.add(user)
        db.session.commit()
        return user

@pytest.fixture
def sample_users(client):
    """Create multiple sample users for testing"""
    with app.app_context():
        users_data = [
            {'username': 'john_doe', 'email': 'john.doe@example.com', 'password': 'SecurePass123!'},
            {'username': 'jane_smith', 'email': 'jane.smith@example.com', 'password': 'MyPass456@'},
            {'username': 'admin_user', 'email': 'admin@example.com', 'password': 'AdminPass789#'},
            {'username': 'demo_user', 'email': 'demo@example.com', 'password': 'DemoPass2024$'},
            {'username': 'test_account', 'email': 'test.account@example.com', 'password': 'TestPass999%'}
        ]
        
        users = []
        for user_data in users_data:
            user = User(username=user_data['username'], email=user_data['email'])
            user.set_password(user_data['password'])
            db.session.add(user)
            users.append({
                'user': user,
                'username': user_data['username'],
                'email': user_data['email'],
                'password': user_data['password']
            })
        
        db.session.commit()
        return users

@pytest.fixture
def sample_user_data():
    """Sample user data for testing (not persisted)"""
    return {
        'valid_user': {
            'username': 'newuser123',
            'email': 'newuser123@example.com',
            'password': 'ValidPassword123',
            'confirm_password': 'ValidPassword123'
        },
        'short_password': {
            'username': 'shortpass',
            'email': 'shortpass@example.com',
            'password': '12345',
            'confirm_password': '12345'
        },
        'mismatch_password': {
            'username': 'mismatch',
            'email': 'mismatch@example.com',
            'password': 'Password123',
            'confirm_password': 'DifferentPass456'
        },
        'invalid_email': {
            'username': 'invalidemail',
            'email': 'notanemail',
            'password': 'Password123',
            'confirm_password': 'Password123'
        },
        'special_chars_username': {
            'username': 'user_with_special_chars_123',
            'email': 'special@example.com',
            'password': 'Password123',
            'confirm_password': 'Password123'
        }
    }

