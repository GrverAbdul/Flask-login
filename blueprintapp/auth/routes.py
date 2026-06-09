# blueprintapp/auth/routes.py

from flask import (
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import (
    login_user,
    logout_user,
    login_required
)

# importar extensiones
from blueprintapp.extensions import db, bcrypt

# importar modelo de usuario
from blueprintapp.models import User

# importar blueprint
from blueprintapp.auth import auth_bp


# ==========================
# REGISTRO DE USUARIO
# ==========================
@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        # verificar si el usuario ya existe
        user = User.query.filter_by(username=username).first()

        if user:
            flash(
                "El nombre de usuario ya existe",
                "danger"
            )

            return redirect(
                url_for("auth.register")
            )

        # encriptar contraseña
        hashed_password = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        # crear nuevo usuario
        user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        flash(
            "Usuario registrado correctamente",
            "success"
        )

        return redirect(
            url_for("auth.login")
        )

    return render_template("auth/register.html")


# ==========================
# LOGIN
# ==========================
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(
            username=username
        ).first()

        # comprobar contraseña
        if user and bcrypt.check_password_hash(
                user.password,
                password):

            login_user(user)

            flash(
                "Usuario logueado correctamente",
                "success"
            )

            return redirect(
                url_for("main.dashboard")
            )

        flash(
            "Datos incorrectos",
            "danger"
        )

    return render_template(
        "auth/login.html"
    )


# ==========================
# CERRAR SESION
# ==========================
@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(
        url_for("main.index")
    )