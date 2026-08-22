from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from src.clients.api_client import APIClient, ApiError
from src.controllers.auth_controller import login_required, cargos_required

puesto_bp = Blueprint('puesto', __name__,)


def _client():
    return APIClient(session.get('api_token'))


@puesto_bp.route('/')
@login_required
def index():
    q = request.args.get('q', '').strip()
    page = request.args.get('page', 1, type=int)

    try:
        data = _client().get('/puesto/', params={'page': page, 'per_page': 3})
        puestos = APIClient.as_list(data)
        total_pages = data.get('total_pages', 1)
        current_page = data.get('page', 1)
        has_next = data.get('has_next', False)
        has_prev = data.get('has_prev', False)
    except ApiError as e:
        flash(f'Error al obtener los puestos: {e.message}', 'danger')
        puestos = []
        total_pages = 1
        current_page = 1
        has_next = False
        has_prev = False

    return render_template(
        'puesto/VerPuesto.html',
        puestos=puestos,
        q=q,
        total_pages=total_pages,
        current_page=current_page,
        has_next=has_next,
        has_prev=has_prev
    )

@puesto_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        data = {
            "nombre_puesto": request.form.get('nombre_de_puesto'),
            "descripcion_puesto": request.form.get('descripcion_puesto'),
            "direccion_puesto": request.form.get('direccion_puesto'),
            "encargado_puesto": request.form.get('encargado_puesto'),
            "numero_encargado": request.form.get('numero_encargado'),
            "nit_puesto": request.form.get('nit_puesto'),
            "email_puesto": request.form.get('email_puesto'),
            "georef_puesto": request.form.get('georef_puesto'),
            "id_armamento_puesto": request.form.get('id_armamento_puesto'),
        }
        try:
            _client().post('/puesto/', data)
            flash('Puesto creado exitosamente', 'success')
            return redirect(url_for('puesto.index'))
        except ApiError as e:
            flash(f'Error al crear el puesto: {e.message}', 'danger')

    return render_template('puesto/form_puesto.html')