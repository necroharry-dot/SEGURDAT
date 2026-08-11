from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from src.clients.api_client import APIClient, ApiError
import src.clients.api_client as api_client
print("=" * 50)
print("Archivo importado:", api_client.__file__)
print("Métodos de APIClient:", dir(APIClient))
print("=" * 50)

print("Archivo importado:", api_client.__file__)
print("Métodos de APIClient:", dir(APIClient))

puesto_bp = Blueprint('puesto', __name__,)

def _client():
    cliente = APIClient(session.get('api_token'))
    print("Tipo:", type(cliente))
    print("Métodos:", dir(cliente))
    return cliente

@puesto_bp.route('/')
def index():
    q = request.args.get('q', '').strip()
    try:
        data = _client().get('/puesto/')
        print(f"data: {data}")
        puestos = APIClient.as_list(data)
    except ApiError as e:
        puestos = []

    print("Respuesta API:")
    print(data)

    print("Tipo:", type(data))

    puestos = APIClient.as_list(data)

    print("Lista final:")
    print(puestos) 
    
    return render_template('puesto/VerPuesto.html', puestos=puestos, q=q)

@puesto_bp.route('/nuevo', methods=['GET', 'POST'])
def nuevo():
    if request.method == 'POST':
        data = {
            "nombre_puesto": request.form.get('nombre_puesto'),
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