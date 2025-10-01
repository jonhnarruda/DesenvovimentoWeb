# App/models/alertas.py
from App import db
from datetime import datetime

class Alerta(db.Model):
    __tablename__ = 'alertas'

    id = db.Column(db.Integer, primary_key=True)
    tipo_alerta = db.Column(db.String(100), nullable=False)
    mensagem = db.Column(db.String(255), nullable=False)
    nivel = db.Column(db.String(20), default="Info")  # Info, Warning, Crítico
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    dosagem_id = db.Column(db.Integer, db.ForeignKey("dosagens.id"), nullable=False)

    # --- Relacionamento ---
    dosagem = db.relationship("Dosagem", back_populates="alertas")

    def __repr__(self):
        return f"<Alerta {self.nivel} - {self.mensagem}>"
