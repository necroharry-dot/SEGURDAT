from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from src.clients.api_client import APIClient, ApiError
import src.clients.api_client as api_client
from src.controllers.auth_controller import login_required, cargos_required

print("=" * 50)
print("Archivo importado:", api_client.__file__)
print("Métodos de APIClient:", dir(APIClient))
print("=" * 50)

armamento_bp = Blueprint('armamento', __name__,)

def _client():
    cliente = APIClient(session.get('api_token'))
    print("Tipo:", type(cliente))
    print("Métodos:", dir(cliente))
    return cliente


@armamento_bp.route('/')
@login_required

def index():
    q = request.args.get('q', '').strip()
    page = request.args.get('page', 1, type=int)

    try:
        data = _client().get('/armamento/', params={'page': page, 'per_page': 3})
        armamentos = APIClient.as_list(data)
        meta = data.get('meta', {})
        total_pages = meta.get('total_pages', 1)
        current_page = meta.get('page', 1)
        has_next = meta.get('has_next', False)
        has_prev = meta.get('has_prev', False)
    except ApiError as e:
        flash(f'Error al obtener el armamento: {e.message}', 'danger')
        armamentos = []
        total_pages = 1
        current_page = 1
        has_next = False
        has_prev = False

    return render_template(
        'armamento/VerArmamento.html',
        armamentos=armamentos,
        q=q,
        total_pages=total_pages,
        current_page=current_page,
        has_next=has_next,
        has_prev=has_prev
    )


@armamento_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    try:
        tipos_data = _client().get('/tipo_armamento/')
        tipos_armamento = APIClient.as_list(tipos_data)
    except ApiError:
        tipos_armamento = []

    if request.method == 'POST':
        data = {
            "numero_serial": request.form.get('numero_serial'),
            "numero_salvo": request.form.get('numero_salvo'),
            "fecha_vencimiento": request.form.get('fecha_vencimiento'),
            "estado": request.form.get('estado'),
            "calibre": request.form.get('calibre'),
            "fabricante": request.form.get('fabricante'),
            "numero_cartuchos": request.form.get('numero_cartuchos'),
            "id_tipo_armamento": request.form.get('id_tipo_armamento'),
        }
        try:
            _client().post('/armamento/', data)
            flash('Armamento creado exitosamente', 'success')
            return redirect(url_for('armamento.index'))
        except ApiError as e:
            flash(f'Error al crear el armamento: {e.message}', 'danger')

    return render_template('armamento/form_armamento.html', tipos_armamento=tipos_armamento)


@armamento_bp.route('/editar/<int:id_armamento>', methods=['GET', 'POST'])
@login_required
def editar(id_armamento):
    try:
        tipos_data = _client().get('/tipo_armamento/')
        tipos_armamento = APIClient.as_list(tipos_data)
    except ApiError:
        tipos_armamento = []

    if request.method == 'POST':
        data = {
            "numero_serial": request.form.get('numero_serial'),
            "numero_salvo": request.form.get('numero_salvo'),
            "fecha_vencimiento": request.form.get('fecha_vencimiento'),
            "estado": request.form.get('estado'),
            "calibre": request.form.get('calibre'),
            "fabricante": request.form.get('fabricante'),
            "numero_cartuchos": request.form.get('numero_cartuchos'),
            "id_tipo_armamento": request.form.get('id_tipo_armamento'),
        }
        try:
            _client().put(f'/armamento/{id_armamento}', data)
            flash('Armamento actualizado exitosamente', 'success')
            return redirect(url_for('armamento.index'))
        except ApiError as e:
            flash(f'Error al actualizar el armamento: {e.message}', 'danger')
            armamento = data
            armamento['id'] = id_armamento
            return render_template('armamento/form_armamento.html', armamento=armamento, tipos_armamento=tipos_armamento)

    try:
        armamento = _client().get(f'/armamento/{id_armamento}')
    except ApiError as e:
        flash(f'Error al obtener el armamento: {e.message}', 'danger')
        return redirect(url_for('armamento.index'))

    return render_template('armamento/form_armamento.html', armamento=armamento, tipos_armamento=tipos_armamento)