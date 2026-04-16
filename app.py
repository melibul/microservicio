from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/multiplicar', methods=['GET'])
def multiplicar():
    try:
        # Obtenemos los parámetros de la URL
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        
        resultado = a * b
        
        return jsonify({
            "a": a,
            "b": b,
            "resultado": resultado
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Parámetros inválidos. Asegúrate de enviar números en 'a' y 'b'."}), 400

if __name__ == '__main__':
    # Usamos 0.0.0.0 para que sea accesible desde fuera del contenedor Docker
    app.run(host='0.0.0.0', port=5000, debug=True)

