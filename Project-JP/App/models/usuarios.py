# App/models/usuarios.py
from flask_login import UserMixin
from App import db
from datetime import datetime

class Usuario(db.Model, UserMixin):
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), nullable=False, default="medico")
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)

    # Relacionamento
    recomendacoes = db.relationship("Recomendacao", back_populates="medico")

    def __repr__(self):
        return f"<Usuario {self.nome} ({self.role})>"


