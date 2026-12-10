import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
load_dotenv(os.path.join(basedir, '.env'))

def get_database_uri():
    db_url = os.environ.get('DATABASE_URL') or os.environ.get('DATABASE_URI')
    if db_url:
        if db_url.startswith('postgres://'):
            return db_url.replace('postgres://', 'postgresql://', 1)
        return db_url
    instance_dir = os.path.abspath(os.path.join(basedir, 'instance'))
    os.makedirs(instance_dir, exist_ok=True)
    return 'sqlite:///' + os.path.join(instance_dir, 'study_ai.db')

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hard-to-guess-dev-key'
    SQLALCHEMY_DATABASE_URI = get_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # AI configuration
    AI_PROVIDER = os.environ.get('AI_PROVIDER', 'ollama')
    OLLAMA_BASE_URL = os.environ.get('OLLAMA_BASE_URL', 'http://localhost:11434')
    OLLAMA_MODEL = os.environ.get('OLLAMA_MODEL', 'llama3')
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')
    GEMINI_MODEL = os.environ.get('GEMINI_MODEL', 'gemini-3.8-flash')
    MAX_SUMMARY_INPUT_LENGTH = 15000
    MAX_CHAT_MESSAGE_LENGTH = 10000
    MAX_CHAT_HISTORY_SIZE = 20


class DevelopmentConfig(Config):
    DEBUG = True

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


config = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
