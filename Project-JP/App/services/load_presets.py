from App.models.medicamentos import Medicamento
from App import db, app

def load_presets():
    """Retorna todos os medicamentos como dicionário pronto para usar na calculadora."""
    with app.app_context():
        meds = Medicamento.query.all()
        return {med.nome: med.to_dict() for med in meds}
