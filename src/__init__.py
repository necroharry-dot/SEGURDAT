from flask import Flask, session, redirect, url_for, request


RUTAS_PUBLICAS = {
    "auth.login",
    "static",
}


def create_app(config_name='default'):
    app = Flask(__name__)
    from src.config.config import config
    app.config.from_object(config[config_name])

    from src.controllers.armamento_controller import armamento_bp
    from src.controllers.puesto_controller import puesto_bp
    from src.controllers.home_controller import home_bp
    from src.controllers.Tipo_armamento_controller import tipo_armamento_bp
    from src.controllers.cargo_controller import cargo_bp
    from src.controllers.usuario_controller import usuarios_bp
    from src.controllers.Tipo_de_comunicacion_controller import tipo_comunicacion_bp
    from src.controllers.Comunicacion_controller import comunicacion_bp
    from src.controllers.auth_controller import auth_bp
    from src.controllers.main_controller import main_bp
    app.register_blueprint(puesto_bp, url_prefix='/puestos')
    app.register_blueprint(home_bp, url_prefix='/')
    app.register_blueprint(main_bp, url_prefix='/')
    app.register_blueprint(armamento_bp, url_prefix='/armamento')
    app.register_blueprint(tipo_armamento_bp, url_prefix='/tipo_armamento')
    app.register_blueprint(cargo_bp, url_prefix='/cargo')
    app.register_blueprint(tipo_comunicacion_bp, url_prefix='/tipo_comunicacion')
    app.register_blueprint(usuarios_bp, url_prefix='/usuarios')
    app.register_blueprint(comunicacion_bp, url_prefix='/comunicacion')
    app.register_blueprint(auth_bp, url_prefix='/auth')

    @app.before_request
    def exigir_login():
        if request.endpoint is None:
            return

        if request.endpoint in RUTAS_PUBLICAS:
            return

        if not session.get("token"):
            return redirect(url_for("auth.login"))

    return app