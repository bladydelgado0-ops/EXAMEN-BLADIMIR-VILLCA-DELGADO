from flask import Flask, jsonify, request

app = Flask(__name__)

# Lista inicial de estudiantes
estudiantes = [
    {"id": 1, "nombre": "Ana Flores", "carrera": "Auditoria"},
    {"id": 2, "nombre": "Luis Loza", "carrera": "Sistemas"},
    {"id": 3, "nombre": "Marta Pinto", "carrera": "Derecho"}
]

@app.route('/')
def home():
    return "Bienvenido al sistema de estudiantes"

@app.route('/curso')
def curso():
    return jsonify({
        "curso": "Gestion de estudiantes",
        "semestre": "II-2025",
        "estudiantes": "Bladimir villca delgado"
    })

# GET todos los estudiantes
@app.route('/estudiantes', methods=['GET'])
def get_estudiantes():
    return jsonify(estudiantes)

# GET estudiante por ID
@app.route('/estudiantes/<int:id>', methods=['GET'])
def get_estudiante(id):
    for e in estudiantes:
        if e['id'] == id:
            return jsonify(e)
    return jsonify({"error": "Estudiante no encontrado"})

# POST agregar estudiante
@app.route('/estudiantes', methods=['POST'])
def add_estudiante():
    nuevo = request.get_json()
    if "nombre" in nuevo and "carrera" in nuevo:
        nuevo_id = max([e['id'] for e in estudiantes]) + 1
        nuevo["id"] = nuevo_id
        estudiantes.append(nuevo)
        return jsonify({"mensaje": "Estudiante agregado correctamente"})
    return jsonify({"error": "Datos incompletos"})

# DELETE eliminar estudiante
@app.route('/estudiantes/<int:id>', methods=['DELETE'])
def delete_estudiante(id):
    global estudiantes
    for e in estudiantes:
        if e['id'] == id:
            estudiantes = [est for est in estudiantes if est['id'] != id]
            return jsonify({"mensaje": "Estudiante eliminado correctamente"})
    return jsonify({"error": "Estudiante no encontrado"})

if __name__ == '__main__':
    app.run(debug=True)