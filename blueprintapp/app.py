# blueprintapp/app.py
# fabrica de aplicaciones flask

from flask import Flask, render_template

# importar extensiones creadas en extensions.py
from blueprintapp.extensions import (
    db,
    migrate,
    bcrypt,
    login_manager
)

# importar modelo de usuario para flask-login
from blueprintapp.models import User


def create_app():

    # crear aplicacion flask
    app = Flask(__name__, template_folder='templates')

    # cargar configuracion desde config.py
    app.config.from_object("blueprintapp.config.Config")

    # iniciar extensiones
    db.init_app(app)
    migrate.init_app(app, db)

    # inicializar bcrypt para encriptar contraseñas
    bcrypt.init_app(app)

    # inicializar flask-login
    login_manager.init_app(app)

    # funcion utilizada por flask-login para recuperar
    # el usuario que tiene la sesion iniciada
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # importar blueprints del sistema de autenticacion
    from blueprintapp.auth import auth_bp
    from blueprintapp.main import main_bp

    # importar blueprints del sistema TechBol
    from blueprintapp.clientes.routes import bp_clientes
    from blueprintapp.productos.routes import bp_productos
    from blueprintapp.pedidos.routes import bp_pedidos

    # registrar blueprints de autenticacion
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    # registrar blueprints del sistema TechBol
    app.register_blueprint(bp_clientes, url_prefix="/clientes")
    app.register_blueprint(bp_productos, url_prefix="/productos")
    app.register_blueprint(bp_pedidos, url_prefix="/pedidos")

    # crear las tablas si no existen
    with app.app_context():
        db.create_all()

    # ✅ RUTA RAÍZ (ESTO SOLUCIONA TODO)
    @app.route("/")
    def home():
        return render_template("home.html")

    return app