# App/models/pacientes.py
from App import db
from datetime import date, datetime

class Paciente(db.Model):
    __tablename__ = 'pacientes'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # --- Informações pessoais ---
    nome = db.Column(db.String(100), nullable=False)
    data_nascimento = db.Column(db.Date, nullable=False)
    sexo = db.Column(db.String(10), nullable=False)  # 'Masculino', 'Feminino', 'Outro'
    cpf = db.Column(db.String(20), unique=True, nullable=True)
    telefone = db.Column(db.String(20), nullable=True)
    email = db.Column(db.String(100), nullable=True)
    endereco = db.Column(db.String(200), nullable=True)

    # --- Informações médicas ---
    motivo_entrada = db.Column(db.String(200), nullable=False)
    descricao_sintomas = db.Column(db.Text, nullable=True)
    alergias = db.Column(db.String(200), nullable=True)
    condicoes_preexistentes = db.Column(db.String(200), nullable=True)
    peso_kg = db.Column(db.Float, nullable=True)
    altura_cm = db.Column(db.Float, nullable=True)
    tipo_sanguineo = db.Column(db.String(5), nullable=True)  # Ex: A+, O-, AB+

    # --- Auditoria ---
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    ultima_atualizacao = db.Column(db.DateTime, onupdate=datetime.utcnow)

    # --- Relacionamentos ---
    dosagens = db.relationship("Dosagem", back_populates="paciente", cascade="all, delete-orphan")
    recomendacoes = db.relationship("Recomendacao", back_populates="paciente", cascade="all, delete-orphan")
    leito = db.relationship("Leito", back_populates="paciente", uselist=False)

    # --- Métodos úteis ---
    def calcular_idade(self):
        hoje = date.today()
        return hoje.year - self.data_nascimento.year - (
            (hoje.month, hoje.day) < (self.data_nascimento.month, self.data_nascimento.day)
        )

    def imc(self):
        if self.peso_kg and self.altura_cm:
            return round(self.peso_kg / ((self.altura_cm / 100) ** 2), 2)
        return None

    def __repr__(self):
        return f"<Paciente {self.nome} - {self.cpf}>"
