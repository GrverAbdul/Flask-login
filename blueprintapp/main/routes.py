# blueprintapp/main/routes.py

from flask import render_template
from flask_login import login_required

from blueprintapp.main import main_bp


# pagina principal
@main_bp.route("/")
def index():

    return render_template(
        "main/index.html"
    )


# dashboard protegido
@main_bp.route("/dashboard")
@login_required
def dashboard():

    return render_template(
        "main/dashboard.html"
    )