import os
from flask import Flask
from app.config import config
from app.extensions import db, login_manager, migrate, csrf

def create_app(config_name=None):
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
        
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        from app.models.user import User
        return User.query.get(int(user_id))
    
    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.auth import auth_bp
    from app.routes.notes import notes_bp, subjects_bp
    from app.routes.summariser import summariser_bp
    from app.routes.tutor import tutor_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(notes_bp)
    app.register_blueprint(subjects_bp)
    app.register_blueprint(summariser_bp)
    app.register_blueprint(tutor_bp)

    @app.template_filter('initials')
    def initials_filter(user_or_name):
        if hasattr(user_or_name, 'first_name') and hasattr(user_or_name, 'last_name'):
            f = getattr(user_or_name, 'first_name', '')
            l = getattr(user_or_name, 'last_name', '')
            f_init = f.strip()[0].upper() if f and f.strip() else ''
            l_init = l.strip()[0].upper() if l and l.strip() else ''
            if f_init and l_init:
                return f"{f_init}{l_init}"
            elif f_init:
                return f"{f_init}{f_init}"
        
        name = getattr(user_or_name, 'name', None) or str(user_or_name)
        if not name or not isinstance(name, str):
            return 'U'
        parts = name.strip().split()
        if len(parts) >= 2:
            return (parts[0][0] + parts[1][0]).upper()
        elif len(parts) == 1:
            w = parts[0]
            if len(w) >= 2:
                return (w[0] + w[1]).upper()
            elif len(w) == 1:
                return w[0].upper()
        return 'U'



    
    # Create database tables for development/testing if they don't exist
    os.makedirs(app.instance_path, exist_ok=True)
    with app.app_context():
        db.create_all()
        if db.engine.dialect.name == 'sqlite':
            try:
                inspector = db.inspect(db.engine)
                columns = [c['name'] for c in inspector.get_columns('users')]
                with db.engine.begin() as conn:
                    if 'first_name' not in columns:
                        conn.execute(db.text("ALTER TABLE users ADD COLUMN first_name VARCHAR(50) DEFAULT ''"))
                    if 'last_name' not in columns:
                        conn.execute(db.text("ALTER TABLE users ADD COLUMN last_name VARCHAR(50) DEFAULT ''"))
                
                # Migrate existing users if necessary
                from app.models.user import User
                users_to_fix = User.query.filter((User.first_name == '') | (User.first_name == None) | (User.last_name == '') | (User.last_name == None)).all()
                if users_to_fix:
                    for user in users_to_fix:
                        if user.name:
                            parts = user.name.strip().split(maxsplit=1)
                            if not user.first_name:
                                user.first_name = parts[0] if parts else 'User'
                            if not user.last_name:
                                user.last_name = parts[1] if len(parts) > 1 else 'Student'
                    db.session.commit()
            except Exception as e:
                app.logger.error(f"Migration error: {e}")
                db.session.rollback()

    # Register CLI commands
    @app.cli.command('gemini-test')
    def gemini_test_command():
        """Verify Gemini API connectivity with a test prompt."""
        import click
        from app.services.gemini_service import generate_text
        click.echo("Testing connection to Gemini API...")
        try:
            prompt = "Hello! Please reply with 'Study AI Gemini integration successful'."
            response_text = generate_text(prompt)
            click.echo(click.style("Success!", fg="green"))
            click.echo(f"Response: {response_text}")
        except Exception as e:
            click.echo(click.style(f"Error: {str(e)}", fg="red"))
        
    return app

