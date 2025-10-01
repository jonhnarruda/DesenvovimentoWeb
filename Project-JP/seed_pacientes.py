from App import db, create_app
from App.models.pacientes import Paciente
from datetime import date

def seed_pacientes():
    pacientes = [
        {
            "nome": "João Silva",
            "data_nascimento": date(1985, 3, 15),
            "sexo": "Masculino",
            "cpf": "111.111.111-11",
            "telefone": "48999991111",
            "email": "joao.silva@email.com",
            "endereco": "Rua das Flores, 123",
            "motivo_entrada": "Dor abdominal",
            "descricao_sintomas": "Cólicas intensas",
            "alergias": "Nenhuma",
            "condicoes_preexistentes": "Hipertensão",
            "peso_kg": 78,
            "altura_cm": 175,
            "tipo_sanguineo": "O+"
        },
        {
            "nome": "Maria Oliveira",
            "data_nascimento": date(1992, 7, 22),
            "sexo": "Feminino",
            "cpf": "222.222.222-22",
            "telefone": "48988882222",
            "email": "maria.oliveira@email.com",
            "endereco": "Av. Central, 456",
            "motivo_entrada": "Febre alta",
            "descricao_sintomas": "Febre e dor de cabeça",
            "alergias": "Penicilina",
            "condicoes_preexistentes": "Nenhuma",
            "peso_kg": 62,
            "altura_cm": 168,
            "tipo_sanguineo": "A-"
        },
        {
            "nome": "Carlos Souza",
            "data_nascimento": date(1978, 11, 5),
            "sexo": "Masculino",
            "cpf": "333.333.333-33",
            "telefone": "48977773333",
            "email": "carlos.souza@email.com",
            "endereco": "Rua do Sol, 789",
            "motivo_entrada": "Fratura no braço",
            "descricao_sintomas": "Braço esquerdo inchado",
            "alergias": "Nenhuma",
            "condicoes_preexistentes": "Diabetes",
            "peso_kg": 85,
            "altura_cm": 180,
            "tipo_sanguineo": "B+"
        },
        {
            "nome": "Ana Pereira",
            "data_nascimento": date(2000, 2, 28),
            "sexo": "Feminino",
            "cpf": "444.444.444-44",
            "telefone": "48966664444",
            "email": "ana.pereira@email.com",
            "endereco": "Rua Verde, 101",
            "motivo_entrada": "Dor de garganta",
            "descricao_sintomas": "Inflamação e rouquidão",
            "alergias": "Nenhuma",
            "condicoes_preexistentes": "Asma",
            "peso_kg": 55,
            "altura_cm": 162,
            "tipo_sanguineo": "AB+"
        },
        {
            "nome": "Pedro Lima",
            "data_nascimento": date(1995, 6, 12),
            "sexo": "Masculino",
            "cpf": "555.555.555-55",
            "telefone": "48955555555",
            "email": "pedro.lima@email.com",
            "endereco": "Av. Mar, 202",
            "motivo_entrada": "Tontura",
            "descricao_sintomas": "Tontura e náusea",
            "alergias": "Nenhuma",
            "condicoes_preexistentes": "Hipotensão",
            "peso_kg": 70,
            "altura_cm": 172,
            "tipo_sanguineo": "O-"
        },
        {
            "nome": "Carla Mendes",
            "data_nascimento": date(1988, 9, 30),
            "sexo": "Feminino",
            "cpf": "666.666.666-66",
            "telefone": "48944446666",
            "email": "carla.mendes@email.com",
            "endereco": "Rua das Palmeiras, 303",
            "motivo_entrada": "Dor nas costas",
            "descricao_sintomas": "Espasmos lombares",
            "alergias": "Aspirina",
            "condicoes_preexistentes": "Hérnia de disco",
            "peso_kg": 68,
            "altura_cm": 165,
            "tipo_sanguineo": "A+"
        },
        {
            "nome": "Rafael Gomes",
            "data_nascimento": date(1990, 1, 10),
            "sexo": "Masculino",
            "cpf": "777.777.777-77",
            "telefone": "48933337777",
            "email": "rafael.gomes@email.com",
            "endereco": "Rua Nova, 404",
            "motivo_entrada": "Infecção urinária",
            "descricao_sintomas": "Dor ao urinar",
            "alergias": "Nenhuma",
            "condicoes_preexistentes": "Nenhuma",
            "peso_kg": 74,
            "altura_cm": 178,
            "tipo_sanguineo": "B-"
        },
        {
            "nome": "Juliana Rocha",
            "data_nascimento": date(2002, 12, 5),
            "sexo": "Feminino",
            "cpf": "888.888.888-88",
            "telefone": "48922228888",
            "email": "juliana.rocha@email.com",
            "endereco": "Av. das Nações, 505",
            "motivo_entrada": "Cólica menstrual",
            "descricao_sintomas": "Cólicas intensas",
            "alergias": "Nenhuma",
            "condicoes_preexistentes": "Endometriose",
            "peso_kg": 58,
            "altura_cm": 160,
            "tipo_sanguineo": "AB-"
        },
        {
            "nome": "Felipe Cardoso",
            "data_nascimento": date(1982, 4, 18),
            "sexo": "Masculino",
            "cpf": "999.999.999-99",
            "telefone": "48911119999",
            "email": "felipe.cardoso@email.com",
            "endereco": "Rua Horizonte, 606",
            "motivo_entrada": "Dor de cabeça",
            "descricao_sintomas": "Enxaqueca frequente",
            "alergias": "Nenhuma",
            "condicoes_preexistentes": "Hipertensão",
            "peso_kg": 80,
            "altura_cm": 177,
            "tipo_sanguineo": "O+"
        },
        {
            "nome": "Bruna Santos",
            "data_nascimento": date(1998, 8, 8),
            "sexo": "Feminino",
            "cpf": "000.000.000-00",
            "telefone": "48900000000",
            "email": "bruna.santos@email.com",
            "endereco": "Av. Flor, 707",
            "motivo_entrada": "Gripe",
            "descricao_sintomas": "Febre, tosse e dor de garganta",
            "alergias": "Nenhuma",
            "condicoes_preexistentes": "Asma",
            "peso_kg": 60,
            "altura_cm": 165,
            "tipo_sanguineo": "A-"
        }
    ]

    for p_data in pacientes:
        if not Paciente.query.filter_by(cpf=p_data["cpf"]).first():
            paciente = Paciente(**p_data)
            db.session.add(paciente)

    db.session.commit()
    print("✅ Pacientes iniciais inseridos com sucesso!")

# Executa o seed dentro do contexto do app
if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        seed_pacientes()
