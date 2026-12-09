from flask import Blueprint

divisions_bp = Blueprint("divisions", __name__, url_prefix="/division")

@divisions_bp.get("/")
def list_divisions():
    pass