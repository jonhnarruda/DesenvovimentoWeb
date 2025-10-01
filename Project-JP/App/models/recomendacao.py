# App/models/recomendacao.py
from App import db
from datetime import datetime

class Recomendacao(db.Model):
    __tablename__ = 'recomendacoes'

    id = db.Column(db.Integer, primary_key=True)
    paciente_id = db.Column(db.Integer, db.ForeignKey("pacientes.id"), nullable=False)
    medico_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)

    descricao = db.Column(db.Text, nullable=False)
    prioridade = db.Column(db.String(20), default="Normal")
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)

    # --- Relacionamentos ---
    paciente = db.relationship("Paciente", back_populates="recomendacoes")
    medico = db.relationship("Usuario", back_populates="recomendacoes")

    def __repr__(self):
        return f"<Recomendacao {self.prioridade} para {self.paciente.nome}>"
