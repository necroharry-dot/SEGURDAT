from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from src.clients.api_client import APIClient, ApiError
import src.clients.api_client as api_client

print("=" * 50)
print("Archivo importado:", api_client.__file__)
print("Métodos de APIClient:", dir(APIClient))
print("=" * 50)

print("Archivo importado:", api_client.__file__)
print("Métodos de APIClient:", dir(APIClient))

armamento_bp = Blueprint('armamento', __name__,)

def _client():
    cliente = APIClient(session.get('api_token'))
    print("Tipo:", type(cliente))
    print("Métodos:", dir(cliente))
    return cliente

@armamento_bp.route('/')
def index():
    q = request.args.get('q', '').strip()
    try:
        data = _client().get('/armamento/')
        armamentos = APIClient.as_list(data)
    except ApiError as e:
        flash(f'Error al obtener el armamento: {e.message}', 'danger')
        armamentos = []

    return render_template('armamento/VerArmamento.html', armamentos=armamentos, q=q)

@armamento_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    try:
        tipos_data = _client().get('/tipos_armamento/')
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