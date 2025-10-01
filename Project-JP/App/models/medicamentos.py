# App/models/medicamentos.py
from App import db

class Medicamento(db.Model):
    __tablename__ = 'medicamentos'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False, unique=True)
    principio_ativo = db.Column(db.String(100), nullable=True)
    concentracao = db.Column(db.String(50), nullable=True)
    forma_farmaceutica = db.Column(db.String(50), nullable=True)
    fabricante = db.Column(db.String(100), nullable=True)

    # Campos clínicos para calculadora
    conc_mg = db.Column(db.Float, nullable=True)
    conc_mg_unit = db.Column(db.String(10), nullable=True)
    conc_vol = db.Column(db.Float, nullable=True)
    conc_vol_unit = db.Column(db.String(10), nullable=True)
    max_mg_per_kg = db.Column(db.Float, nullable=True)
    min_age = db.Column(db.Float, nullable=True)
    max_total_mg = db.Column(db.Float, nullable=True)

    # Relacionamento
    dosagens = db.relationship("Dosagem", back_populates="medicamento", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Medicamento {self.nome} - {self.concentracao}>"

    # Método para converter em dict (compatível com sua calculadora)
    def to_dict(self):
        return {
            "nome": self.nome,
            "principio_ativo": self.principio_ativo,
            "concentracao": self.concentracao,
            "forma_farmaceutica": self.forma_farmaceutica,
            "fabricante": self.fabricante,
            "conc_mg": self.conc_mg,
            "conc_mg_unit": self.conc_mg_unit,
            "conc_vol": self.conc_vol,
            "conc_vol_unit": self.conc_vol_unit,
            "max_mg_per_kg": self.max_mg_per_kg,
            "min_age": self.min_age,
            "max_total_mg": self.max_total_mg
        }


