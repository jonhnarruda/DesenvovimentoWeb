# App/models/dosagens.py
from App import db
from datetime import datetime

class Dosagem(db.Model):
    __tablename__ = 'dosagens'

    id = db.Column(db.Integer, primary_key=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), nullable=False)
    medicamento_id = db.Column(db.Integer, db.ForeignKey("medicamentos.id"), nullable=False)

    quantidade_mg = db.Column(db.Float, nullable=False)
    frequencia_horas = db.Column(db.Integer, nullable=False)
    via_administracao = db.Column(db.String(50), nullable=True)
    observacoes = db.Column(db.Text, nullable=True)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)

    # --- Relacionamentos ---
    paciente = db.relationship("Paciente", back_populates="dosagens")
    medicamento = db.relationship("Medicamento", back_populates="dosagens")
    alertas = db.relationship("Alerta", back_populates="dosagem", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Dosagem {self.quantidade_mg}mg de {self.medicamento.nome} para {self.paciente.nome}>"
