# blueprintapp/main/__init__.py

from flask import Blueprint

# blueprint principal
main_bp = Blueprint(
    "main",
    __name__
)

# importar rutas
from blueprintapp.main import routes