from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Estudiante(db.Model):
    __tablename__ = "Estudiantes"

    ID = db.Column(db.Integer, primary_key=True)  # ID manual, sin autoincrement
    Nombre = db.Column(db.String(50), nullable=False)
    Apellidos = db.Column(db.String(50), nullable=False)
    Edad = db.Column(db.Integer, nullable=False)
    Carrera = db.Column(db.String(100), nullable=False)
    Universidad = db.Column(db.String(100), nullable=False)

    def to_dict(self):
        return {
            "ID": self.ID,
            "Nombre": self.Nombre,
            "Apellidos": self.Apellidos,
            "Edad": self.Edad,
            "Carrera": self.Carrera,
            "Universidad": self.Universidad
        }
