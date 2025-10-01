# App/models/leito.py
from App import db

class Leito(db.Model):
    __tablename__ = "leitos"

    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(10), nullable=False)
    setor_id = db.Column(db.Integer, db.ForeignKey("setores.id"), nullable=False)
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), nullable=True)

    # --- Relacionamentos ---
    setor = db.relationship("Setor", back_populates="leitos")
    paciente = db.relationship("Paciente", back_populates="leito", uselist=False)

    def __repr__(self):
        return f"<Leito {self.numero} - Setor {self.setor.nome}>"
