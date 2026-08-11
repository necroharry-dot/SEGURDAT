from flask import Blueprint, render_template, request, redirect, url_for, flash
from src.clients.api_client import APIClient, ApiError

comunicacion_bp = Blueprint('comunicacion', __name__)


def _get_tipos_comunicacion(client):
    try:
        return client.get('/tipo_comunicacion/')
    except ApiError as e:
        flash(f'Error al obtener tipos de comunicación: {e}', 'error')
        return []


@comunicacion_bp.route('/')
def index():
    client = APIClient()
    try:
        comunicaciones = client.get('/comunicacion/')
    except ApiError as e:
        comunicaciones = []
        flash(f'Error al obtener comunicaciones: {e}', 'error')

    tipos_comunicacion = _get_tipos_comunicacion(client)
    # Mapa id_tipo_comunicacion -> nombre, para mostrar el nombre en el listado
    tipos_map = {t['id_tipo_comunicacion']: t['nombre_Tcomunicacion'] for t in tipos_comunicacion}

    return render_template(
        'comunicacion/ver_Comunicacion.html',
        comunicaciones=comunicaciones,
        tipos_map=tipos_map
    )


@comunicacion_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    client = APIClient()
    tipos_comunicacion = _get_tipos_comunicacion(client)

    if request.method == 'POST':
        data = {
            'id_tipo_comunicacion': request.form.get('id_tipo_comunicacion'),
            'numero_serial': request.form.get('numero_serial'),
            'modelo': request.form.get('modelo'),
            'imei': request.form.get('imei'),
            'estado': request.form.get('estado'),
            'fabricante': request.form.get('fabricante'),
            'simcard': request.form.get('simcard'),
        }
        try:
            client.post('/comunicacion/', data=data)
            flash('Comunicación creada exitosamente', 'success')
            return redirect(url_for('comunicacion.index'))
        except ApiError as e:
            flash(f'Error al crear comunicación: {e}', 'error')

    return render_template(
        'comunicacion/form_comunicacion.html',
        tipos_comunicacion=tipos_comunicacion,
        comunicacion=None
    )


@comunicacion_bp.route('/editar/<int:id_comunicacion>', methods=['GET', 'POST'])
def editar(id_comunicacion):
    client = APIClient()
    tipos_comunicacion = _get_tipos_comunicacion(client)

    if request.method == 'POST':
        data = {
            'id_tipo_comunicacion': request.form.get('id_tipo_comunicacion'),
            'numero_serial': request.form.get('numero_serial'),
            'modelo': request.form.get('modelo'),
            'imei': request.form.get('imei'),
            'estado': request.form.get('estado'),
            'fabricante': request.form.get('fabricante'),
            'simcard': request.form.get('simcard'),
        }
        try:
            client.put(f'/comunicacion/{id_comunicacion}', data=data)
            flash('Comunicación actualizada exitosamente', 'success')
            return redirect(url_for('comunicacion.index'))
        except ApiError as e:
            flash(f'Error al actualizar comunicación: {e}', 'error')
            comunicacion = {**request.form, 'id_comunicacion': id_comunicacion}
            return render_template(
                'comunicacion/form_comunicacion.html',
                tipos_comunicacion=tipos_comunicacion,
                comunicacion=comunicacion
            )

    try:
        comunicacion = client.get(f'/comunicacion/{id_comunicacion}')
    except ApiError as e:
        flash(f'Error al obtener comunicación: {e}', 'error')
        return redirect(url_for('comunicacion.index'))

    return render_template(
        'comunicacion/form_comunicacion.html',
        tipos_comunicacion=tipos_comunicacion,
        comunicacion=comunicacion
    )