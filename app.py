from flask import Flask, render_template, jsonify
import simulador

app = Flask(__name__)

# Iniciamos los hilos de la lógica al arrancar el servidor
simulador.iniciar_hilos()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/datos')
def datos():
    # Enviamos el estado actual de los hilos al HTML
    return jsonify(simulador.estado_sistema)

if __name__ == '__main__':
    app.run(debug=True)