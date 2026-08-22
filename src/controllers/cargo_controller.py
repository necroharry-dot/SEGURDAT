from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from src.clients.api_client import APIClient, ApiError
from src.controllers.auth_controller import login_required, cargos_required
cargo_bp = Blueprint('cargo', __name__)


def _client():
    return APIClient(session.get('api_token'))


@cargo_bp.route('/')
@login_required
def index():
    q = request.args.get('q', '').strip()
    try:
        data = _client().get('/cargo/')
        cargos = APIClient.as_list(data)
    except ApiError as e:
        cargos = []
        flash(f'Error al cargar los cargos: {e.message}', 'danger')

    return render_template('cargo/Ver_Cargo.html', cargos=cargos, q=q)


@cargo_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        data = {
            "nombre_cargo": request.form.get('nombre_cargo', '').strip(),
        }
        try:
            _client().post('/cargo/', data)
            flash('Cargo creado exitosamente', 'success')
            return redirect(url_for('cargo.index'))
        except ApiError as e:
            flash(f'Error al crear el cargo: {e.message}', 'danger')

    return render_template('cargo/form_Cargo.html')