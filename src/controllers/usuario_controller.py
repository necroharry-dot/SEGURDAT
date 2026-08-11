from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from src.clients.api_client import APIClient, ApiError

usuarios_bp = Blueprint('usuarios', __name__)

def _client():
    return APIClient(session.get('api_token'))

@usuarios_bp.route('/')
def index():
    q = request.args.get('q', '').strip()
    try:
        data = _client().get('/usuarios/')
        usuarios = APIClient.as_list(data)
    except ApiError as e:
        flash(f'Error al obtener los usuarios: {e.message}', 'danger')
        usuarios = []

    return render_template('usuarios/VerUsuarios.html', usuarios=usuarios, q=q)

@usuarios_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    try:
        cargos_data = _client().get('/cargo/')
        cargos = APIClient.as_list(cargos_data)
    except ApiError:
        cargos = []

    if request.method == 'POST':
        data = {
            "nombre": request.form.get('nombre'),
            "documento_identidad": request.form.get('documento_identidad'),
            "celular": request.form.get('celular'),
            "fecha_nacimiento": request.form.get('fecha_nacimiento'),
            "edad": request.form.get('edad'),
            "direccion": request.form.get('direccion'),
            "fecha_ingreso": request.form.get('fecha_ingreso'),
            "eps": request.form.get('eps'),
            "fondo_pension": request.form.get('fondo_pension'),
            "id_cargo": request.form.get('id_cargo'),
            "usuario": request.form.get('usuario'),
            "correo_electronico": request.form.get('correo_electronico'),
            "contrasena": request.form.get('contrasena'),
        }
        try:
            _client().post('/usuarios/', data)
            flash('Usuario creado exitosamente', 'success')
            return redirect(url_for('usuarios.index'))
        except ApiError as e:
            flash(f'Error al crear el usuario: {e.message}', 'danger')

    return render_template('usuarios/form_usuarios.html', cargos=cargos)