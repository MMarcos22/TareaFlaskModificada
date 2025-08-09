import os
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from models import db, Estudiante
from sqlalchemy import text

load_dotenv()

app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)

# Configuración DB
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME')

if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
    raise RuntimeError("Faltan variables de entorno en .env.")

app.config['SQLALCHEMY_DATABASE_URI'] = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

# Ruta para servir index.html
@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

# Rutas API
@app.route('/estudiantes', methods=['GET'])
def get_estudiantes():
    estudiantes = Estudiante.query.order_by(Estudiante.ID).all()
    return jsonify([e.to_dict() for e in estudiantes])

@app.route('/estudiantes/<int:id>', methods=['GET'])
def get_estudiante(id):
    estudiante = Estudiante.query.get_or_404(id)
    return jsonify(estudiante.to_dict())

@app.route('/estudiantes', methods=['POST'])
def add_estudiante():
    data = request.json
    if not data:
        return jsonify({"error": "Datos no enviados"}), 400

    # Buscar el primer ID disponible
    result = db.session.execute(text('SELECT "ID" FROM "Estudiantes" ORDER BY "ID"'))
    ids = [row[0] for row in result]
    new_id = 1
    while new_id in ids:
        new_id += 1

    # Crear nuevo estudiante con el ID manual
    nuevo = Estudiante(
        ID=new_id,
        Nombre=data.get('Nombre'),
        Apellidos=data.get('Apellidos'),
        Edad=data.get('Edad'),
        Carrera=data.get('Carrera'),
        Universidad=data.get('Universidad')
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify(nuevo.to_dict()), 201

@app.route('/estudiantes/<int:id>', methods=['PUT'])
def update_estudiante(id):
    estudiante = Estudiante.query.get_or_404(id)
    data = request.json
    if not data:
        return jsonify({"error": "Datos no enviados"}), 400

    estudiante.Nombre = data.get('Nombre', estudiante.Nombre)
    estudiante.Apellidos = data.get('Apellidos', estudiante.Apellidos)
    estudiante.Edad = data.get('Edad', estudiante.Edad)
    estudiante.Carrera = data.get('Carrera', estudiante.Carrera)
    estudiante.Universidad = data.get('Universidad', estudiante.Universidad)
    db.session.commit()
    return jsonify(estudiante.to_dict())

@app.route('/estudiantes/<int:id>', methods=['DELETE'])
def eliminar_estudiante(id):
    estudiante = Estudiante.query.get(id)
    if not estudiante:
        return jsonify({"error": "Estudiante no encontrado"}), 404

    # Eliminar el estudiante
    db.session.delete(estudiante)

    # Reordenar IDs
    estudiantes_a_reordenar = Estudiante.query.filter(Estudiante.ID > id).order_by(Estudiante.ID).all()
    for est in estudiantes_a_reordenar:
        est.ID -= 1

    db.session.commit()
    return jsonify({"mensaje": "Estudiante eliminado y IDs reordenados correctamente"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
