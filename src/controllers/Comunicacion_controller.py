from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from src.clients.api_client import APIClient, ApiError
from src.controllers.auth_controller import login_required, cargos_required

comunicacion_bp = Blueprint('comunicacion', __name__)


def _client():
    return APIClient(session.get('api_token'))


def _get_tipos_comunicacion(client):
    try:
        data = client.get('/tipo_comunicacion/')
        return APIClient.as_list(data)
    except ApiError as e:
        flash(f'Error al obtener tipos de comunicación: {e}', 'error')
        return []


@comunicacion_bp.route('/')
@login_required
def index():
    q = request.args.get('q', '').strip()
    page = request.args.get('page', 1, type=int)

    params = {'page': page, 'per_page': 3}
    if q:
        params['q'] = q  # el backend debe soportar este filtro; si no, se puede filtrar en memoria

    client = _client()

    try:
        data = client.get('/comunicacion/', params=params)
        comunicaciones = APIClient.as_list(data)
        total_pages = data.get('total_pages', 1)
        current_page = data.get('page', page)
        has_next = data.get('has_next', False)
        has_prev = data.get('has_prev', False)
    except ApiError as e:
        flash(f'Error al obtener comunicaciones: {e.message}', 'danger')
        comunicaciones = []
        total_pages = 1
        current_page = 1
        has_next = False
        has_prev = False

    tipos_comunicacion = _get_tipos_comunicacion(client)
    # Mapa id_tipo_comunicacion -> nombre, para mostrar el nombre en el listado
    tipos_map = {t['id_tipo_comunicacion']: t['nombre_Tcomunicacion'] for t in tipos_comunicacion}

    return render_template(
        'comunicacion/ver_Comunicacion.html',
        comunicaciones=comunicaciones,
        tipos_map=tipos_map,
        q=q,
        total_pages=total_pages,
        current_page=current_page,
        has_next=has_next,
        has_prev=has_prev
    )


@comunicacion_bp.route('/nuevo', methods=['GET', 'POST'])
@login_required
def nuevo():
    tipos_comunicacion = _get_tipos_comunicacion(_client())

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
            _client().post('/comunicacion/', data=data)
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
@login_required
def editar(id_comunicacion):
    client = _client()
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