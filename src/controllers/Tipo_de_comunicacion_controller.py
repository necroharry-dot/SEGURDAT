from flask import Blueprint, render_template, request, redirect, url_for, flash
from src.clients.api_client import APIClient, ApiError
from src.controllers.auth_controller import login_required, cargos_required

tipo_comunicacion_bp = Blueprint('tipo_comunicacion', __name__, url_prefix='/tipo_comunicacion')


@tipo_comunicacion_bp.route('/')
@login_required
def index():
    client = APIClient()
    try:
        data = client.get('/tipo_comunicacion/')
        tipos_comunicacion = client.as_list(data)
    except ApiError as e:
        flash(e.message, 'danger')
        tipos_comunicacion = []

    return render_template('Tipo_de_comunicacion/ver_Tipo_de_comunicacion.html',
                            tipos_comunicacion=tipos_comunicacion)


@tipo_comunicacion_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        nombre = request.form.get('nombre_Tcomunicacion')
        client = APIClient()

        try:
            client.post('/tipo_comunicacion/', {'nombre_Tcomunicacion': nombre})
            flash('Tipo de comunicación creado exitosamente', 'success')
            return redirect(url_for('tipo_comunicacion.index'))
        except ApiError as e:
            flash(e.message, 'danger')
            return render_template('Tipo_de_comunicacion/form_Tipo_de_comunicacion.html')

    return render_template('Tipo_de_comunicacion/form_Tipo_de_comunicacion.html')


@tipo_comunicacion_bp.route('/editar/<int:id_tipo_comunicacion>', methods=['GET', 'POST'])
def editar(id_tipo_comunicacion):
    client = APIClient()

    if request.method == 'POST':
        nombre = request.form.get('nombre_Tcomunicacion')

        try:
            client.put(f'/tipo_comunicacion/{id_tipo_comunicacion}', {'nombre_Tcomunicacion': nombre})
            flash('Tipo de comunicación actualizado exitosamente', 'success')
            return redirect(url_for('tipo_comunicacion.index'))
        except ApiError as e:
            flash(e.message, 'danger')

    try:
        tipo_comunicacion = client.get(f'/tipo_comunicacion/{id_tipo_comunicacion}')
    except ApiError as e:
        flash(e.message, 'danger')
        return redirect(url_for('tipo_comunicacion.index'))

    return render_template('Tipo_de_comunicacion/form_Tipo_de_comunicacion.html',
                            tipo_comunicacion=tipo_comunicacion)