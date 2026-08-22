from functools import wraps

from flask import Blueprint, render_template, request, redirect, url_for, session, flash

from src.clients.api_client import APIClient, ApiError

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    # Si ya hay sesión activa, no tiene sentido volver a mostrar el login
    if session.get("token"):
        return redirect(url_for("home.index"))

    if request.method == "POST":
        correo = request.form.get("correo", "").strip()
        password = request.form.get("password", "")

        if not correo or not password:
            flash("Correo electrónico y contraseña son obligatorios", "error")
            return render_template("auth/login.html")

        payload = {
            "email": correo,      # el backend espera "email" (mismo patrón que auth_routes.py -> register())
            "password": password,
        }

        try:
            data = APIClient().post("/auth/login", data=payload)
        except ApiError as e:
            # ApiError debería traer el mensaje que ya devuelve el backend,
            # ej. "Correo electrónico o contraseña incorrectos"
            flash(str(e), "error")
            return render_template("auth/login.html")

        token = data.get("token") or data.get("access_token")
        usuario = data.get("usuario") or data.get("user")

        if not token:
            flash("No se recibió el token de acceso, revisa la respuesta del backend", "error")
            return render_template("auth/login.html")

        session["token"] = token
        if usuario:
            session["usuario"] = usuario

        flash("Bienvenido a SEGURDAT", "success")
        return redirect(url_for("home.index"))

    return render_template("auth/login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("Sesión cerrada correctamente", "success")
    return redirect(url_for("auth.login"))


def login_required(f):
    @wraps(f)
    def decorada(*args, **kwargs):
        if not session.get("token"):
            flash("Debes iniciar sesión para continuar", "error")
            return redirect(url_for("auth.login"))
        return f(*args, **kwargs)
    return decorada


def cargos_required(*cargos_permitidos):
    """Uso: @cargos_required('Administrador', 'Supervisor')"""
    def wrapper(f):
        @wraps(f)
        def decorada(*args, **kwargs):
            if not session.get("token"):
                flash("Debes iniciar sesión para continuar", "error")
                return redirect(url_for("auth.login"))

            usuario = session.get("usuario") or {}
            cargo_actual = usuario.get("cargo") or usuario.get("nombre_cargo")

            if cargo_actual not in cargos_permitidos:
                flash("No tienes permisos para acceder a esta sección", "error")
                return redirect(url_for("home.index"))

            return f(*args, **kwargs)
        return decorada
    return wrapper