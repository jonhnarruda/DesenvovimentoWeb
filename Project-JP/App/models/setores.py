# App/models/setores.py
from App import db

class Setor(db.Model):
    __tablename__ = "setores"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), unique=True, nullable=False)

    # --- Relacionamento ---
    leitos = db.relationship("Leito", back_populates="setor", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Setor {self.nome}>"
