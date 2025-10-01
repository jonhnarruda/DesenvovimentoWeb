# App/models/__init__.py

# Importando o SQLAlchemy do app principal
from App import db

# Importando todos os modelos
from App.models.pacientes import Paciente
from App.models.dosagens import Dosagem
from App.models.alertas import Alerta
from App.models.medicamentos import Medicamento
from App.models.recomendacao import Recomendacao
from App.models.usuarios import Usuario
from App.models.leitos import Leito
from App.models.setores import Setor

# Agora todos os modelos estão registrados no SQLAlchemy
# e podem ser usados em db.create_all() sem erros

