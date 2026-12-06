from flask import Flask, render_template
from app.extensions import init_db
from src.modules.league_structure.teams.interfaces.routes import teams_bp
from app.config import Config

def create_app() -> Flask:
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