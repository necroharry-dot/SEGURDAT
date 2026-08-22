from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from src.clients.api_client import APIClient, ApiError
from src.controllers.auth_controller import login_required, cargos_required

tipo_armamento_bp = Blueprint('tipo_armamento', __name__)


def _client():
    return APIClient(session.get('api_token'))


@tipo_armamento_bp.route('/')
@login_required
def index():
    q = request.args.get('q', '').strip()
    try:
        data = _client().get('/tipo_armamento/')
        tipos_armamento = APIClient.as_list(data)
    except ApiError as e:
        tipos_armamento = []
        flash(f'Error al cargar los tipos de armamento: {e.message}', 'danger')

    return render_template('tipo_armamento/Ver_TipoArmamento.html', tipos_armamento=tipos_armamento, q=q)


@tipo_armamento_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        data = {
            "nombre": request.form.get('nombre_tipo_armamento', '').strip(),
        }
        try:
            _client().post('/tipo_armamento/', data)
            flash('Tipo de armamento creado exitosamente', 'success')
            return redirect(url_for('tipo_armamento.index'))
        except ApiError as e:
            flash(f'Error al crear el tipo de armamento: {e.message}', 'danger')

    return render_template('tipo_armamento/form_TipoArmamento.html')