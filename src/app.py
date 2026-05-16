from flask import Flask, render_template

app = Flask (__name__)






@app.route("/")
def index():
    return render_template('index.html')

@app.route("/index")
def indexin():
    return render_template('index.html')

@app.route("/Crearrevista")
def revistadesupervision():
    return render_template('crearrevista.html')

@app.route("/VerRevista")
def verrevista():
    return render_template('verrevista.html')



@app.route("/CrearPuesto")
def crearpuestesito():
    return render_template('crearPuesto.html')


@app.route("/VerPuesto")
def verpuesto():
    return render_template('verPuesto.html')


@app.route("/CrearRevista")
def crearrevista():
    return render_template('crearRevista.html')






if __name__== '__main__':
    app.run(debug=True)

