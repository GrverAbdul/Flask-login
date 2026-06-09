# blueprintapp/auth/__init__.py

from flask import Blueprint

# blueprint para todas las rutas de autenticacion
auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)

# importar las rutas
from blueprintapp.auth import routes