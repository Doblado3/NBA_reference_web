from flask import Flask, render_template
from .extensions import init_db
from .config import Config

def create_app() -> Flask:
    # Avoid circular import
    from src.modules.league_structure.teams.interfaces.routes import teams_bp

    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
        )
    
    app.config.from_object(Config)
    
    init_db(app)
    app.register_blueprint(teams_bp)
    
    @app.get("/")
    def home():
        return render_template("home.html")
    
    return app