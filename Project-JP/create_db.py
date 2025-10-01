from App import create_app, db
from App.models import Usuario, Paciente, Medicamento, Dosagem, Alerta


app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()
    print("Tabelas registradas:", db.metadata.tables.keys())

