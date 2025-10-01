from App import db, create_app
from App.models.pacientes import Paciente
from App.models.medicamentos import Medicamento
from App.models.dosagens import Dosagem
from App.models.leitos import Leito
from App.models.setores import Setor
from App.models.usuarios import Usuario
from App.models.recomendacao import Recomendacao
from datetime import date
import random
from werkzeug.security import generate_password_hash

app = create_app()

def seed_hospital():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # --- Criar setores ---
        setor1 = Setor(nome="Clínico Geral")
        setor2 = Setor(nome="Pediatria")
        setor3 = Setor(nome="UTI")
        db.session.add_all([setor1, setor2, setor3])
        db.session.commit()

        # --- Criar leitos ---
        leitos = []
        for i in range(1, 11):
            leitos.append(Leito(numero=str(i), setor=setor1))
        for i in range(11, 16):
            leitos.append(Leito(numero=str(i), setor=setor2))
        for i in range(16, 21):
            leitos.append(Leito(numero=str(i), setor=setor3))
        db.session.add_all(leitos)
        db.session.commit()

        # --- Criar usuários (médicos) ---
        medico1 = Usuario(nome="Dr. João Silva", email="joao@hospital.com", senha_hash=generate_password_hash("123"), role="medico")
        medico2 = Usuario(nome="Dra. Ana Costa", email="ana@hospital.com", senha_hash=generate_password_hash("123"), role="medico")
        db.session.add_all([medico1, medico2])
        db.session.commit()

        # --- Criar medicamentos ---

# 3 Comprimidos
        med1 = Medicamento(
            nome="Paracetamol 500mg comprimido",
            principio_ativo="Paracetamol",
            concentracao="500mg",
            forma_farmaceutica="Comprimido",
            fabricante="Genérico",
            conc_mg=500,
            conc_mg_unit="mg",
            conc_vol=1,
            conc_vol_unit="comprimido",
            max_mg_per_kg=75,
            min_age=0.25,
            max_total_mg=4000
        )

        med2 = Medicamento(
            nome="Ibuprofeno 600mg comprimido",
            principio_ativo="Ibuprofeno",
            concentracao="600mg",
            forma_farmaceutica="Comprimido",
            fabricante="Genérico",
            conc_mg=600,
            conc_mg_unit="mg",
            conc_vol=1,
            conc_vol_unit="comprimido",
            max_mg_per_kg=40,
            min_age=12,
            max_total_mg=2400
        )

        med3 = Medicamento(
            nome="Aspirina 500mg comprimido",
            principio_ativo="Ácido Acetilsalicílico",
            concentracao="500mg",
            forma_farmaceutica="Comprimido",
            fabricante="Genérico",
            conc_mg=500,
            conc_mg_unit="mg",
            conc_vol=1,
            conc_vol_unit="comprimido",
            max_mg_per_kg=50,
            min_age=12,
            max_total_mg=4000
        )

        # 3 Cápsulas
        med4 = Medicamento(
            nome="Omeprazol 20mg cápsula",
            principio_ativo="Omeprazol",
            concentracao="20mg",
            forma_farmaceutica="Cápsula",
            fabricante="Genérico",
            conc_mg=20,
            conc_mg_unit="mg",
            conc_vol=1,
            conc_vol_unit="capsula",
            max_mg_per_kg=1,
            min_age=12,
            max_total_mg=40
        )

        med5 = Medicamento(
            nome="Fluoxetina 20mg cápsula",
            principio_ativo="Fluoxetina",
            concentracao="20mg",
            forma_farmaceutica="Cápsula",
            fabricante="Genérico",
            conc_mg=20,
            conc_mg_unit="mg",
            conc_vol=1,
            conc_vol_unit="capsula",
            max_mg_per_kg=1,
            min_age=12,
            max_total_mg=80
        )

        med6 = Medicamento(
            nome="Vitamina D 1000UI cápsula",
            principio_ativo="Vitamina D3",
            concentracao="1000UI",
            forma_farmaceutica="Cápsula",
            fabricante="Genérico",
            conc_mg=1000,
            conc_mg_unit="UI",
            conc_vol=1,
            conc_vol_unit="capsula",
            max_mg_per_kg=50,
            min_age=0.25,
            max_total_mg=4000
        )

        # 3 Soluções / Gotas / Injetáveis
        med7 = Medicamento(
            nome="Amoxicilina 500mg/5ml",
            principio_ativo="Amoxicilina",
            concentracao="500mg/5ml",
            forma_farmaceutica="Solução oral",
            fabricante="Genérico",
            conc_mg=500,
            conc_mg_unit="mg",
            conc_vol=5,
            conc_vol_unit="ml",
            max_mg_per_kg=90,
            min_age=0.5,
            max_total_mg=3000
        )

        med8 = Medicamento(
            nome="Dipirona 500mg/ml",
            principio_ativo="Metamizol",
            concentracao="500mg/ml",
            forma_farmaceutica="Solução injetável",
            fabricante="Genérico",
            conc_mg=500,
            conc_mg_unit="mg",
            conc_vol=1,
            conc_vol_unit="ml",
            max_mg_per_kg=60,
            min_age=0.25,
            max_total_mg=4000
        )

        med9 = Medicamento(
            nome="Ibuprofeno 100mg/5ml",
            principio_ativo="Ibuprofeno",
            concentracao="100mg/5ml",
            forma_farmaceutica="Solução oral",
            fabricante="Genérico",
            conc_mg=100,
            conc_mg_unit="mg",
            conc_vol=5,
            conc_vol_unit="ml",
            max_mg_per_kg=40,
            min_age=0.25,
            max_total_mg=2400
        )

        # Adicionar no banco
        db.session.add_all([med1, med2, med3, med4, med5, med6, med7, med8, med9])
        db.session.commit()


        # --- Criar pacientes ---
        pacientes = [
    Paciente(
        nome="João Silva",
        data_nascimento=date(1985, 3, 15),
        sexo="Masculino",
        cpf="111.111.111-11",
        telefone="48999991111",
        email="joao.silva@email.com",
        endereco="Rua das Flores, 123",
        motivo_entrada="Dor abdominal",
        descricao_sintomas="Cólicas intensas",
        alergias="Nenhuma",
        condicoes_preexistentes="Hipertensão",
        peso_kg=78,
        altura_cm=175,
        tipo_sanguineo="O+"
    ),
    Paciente(
        nome="Maria Oliveira",
        data_nascimento=date(1992, 7, 22),
        sexo="Feminino",
        cpf="222.222.222-22",
        telefone="48988882222",
        email="maria.oliveira@email.com",
        endereco="Av. Central, 456",
        motivo_entrada="Febre alta",
        descricao_sintomas="Febre e dor de cabeça",
        alergias="Penicilina",
        condicoes_preexistentes="Nenhuma",
        peso_kg=62,
        altura_cm=168,
        tipo_sanguineo="A-"
    ),
    Paciente(
        nome="Carlos Souza",
        data_nascimento=date(1978, 11, 5),
        sexo="Masculino",
        cpf="333.333.333-33",
        telefone="48977773333",
        email="carlos.souza@email.com",
        endereco="Rua do Sol, 789",
        motivo_entrada="Fratura no braço",
        descricao_sintomas="Braço esquerdo inchado",
        alergias="Nenhuma",
        condicoes_preexistentes="Diabetes",
        peso_kg=85,
        altura_cm=180,
        tipo_sanguineo="B+"
    ),
    Paciente(
        nome="Ana Pereira",
        data_nascimento=date(2000, 2, 28),
        sexo="Feminino",
        cpf="444.444.444-44",
        telefone="48966664444",
        email="ana.pereira@email.com",
        endereco="Rua Verde, 101",
        motivo_entrada="Dor de garganta",
        descricao_sintomas="Inflamação e rouquidão",
        alergias="Nenhuma",
        condicoes_preexistentes="Asma",
        peso_kg=55,
        altura_cm=162,
        tipo_sanguineo="AB+"
    ),
    Paciente(
        nome="Pedro Lima",
        data_nascimento=date(1995, 6, 12),
        sexo="Masculino",
        cpf="555.555.555-55",
        telefone="48955555555",
        email="pedro.lima@email.com",
        endereco="Av. Mar, 202",
        motivo_entrada="Tontura",
        descricao_sintomas="Tontura e náusea",
        alergias="Nenhuma",
        condicoes_preexistentes="Hipotensão",
        peso_kg=70,
        altura_cm=172,
        tipo_sanguineo="O-"
    ),
    Paciente(
        nome="Carla Mendes",
        data_nascimento=date(1988, 9, 30),
        sexo="Feminino",
        cpf="666.666.666-66",
        telefone="48944446666",
        email="carla.mendes@email.com",
        endereco="Rua das Palmeiras, 303",
        motivo_entrada="Dor nas costas",
        descricao_sintomas="Espasmos lombares",
        alergias="Aspirina",
        condicoes_preexistentes="Hérnia de disco",
        peso_kg=68,
        altura_cm=165,
        tipo_sanguineo="A+"
    ),
    Paciente(
        nome="Rafael Gomes",
        data_nascimento=date(1990, 1, 10),
        sexo="Masculino",
        cpf="777.777.777-77",
        telefone="48933337777",
        email="rafael.gomes@email.com",
        endereco="Rua Nova, 404",
        motivo_entrada="Infecção urinária",
        descricao_sintomas="Dor ao urinar",
        alergias="Nenhuma",
        condicoes_preexistentes="Nenhuma",
        peso_kg=74,
        altura_cm=178,
        tipo_sanguineo="B-"
    ),
    Paciente(
        nome="Juliana Rocha",
        data_nascimento=date(2002, 12, 5),
        sexo="Feminino",
        cpf="888.888.888-88",
        telefone="48922228888",
        email="juliana.rocha@email.com",
        endereco="Av. das Nações, 505",
        motivo_entrada="Cólica menstrual",
        descricao_sintomas="Cólicas intensas",
        alergias="Nenhuma",
        condicoes_preexistentes="Endometriose",
        peso_kg=58,
        altura_cm=160,
        tipo_sanguineo="AB-"
    ),
    Paciente(
        nome="Felipe Cardoso",
        data_nascimento=date(1982, 4, 18),
        sexo="Masculino",
        cpf="999.999.999-99",
        telefone="48911119999",
        email="felipe.cardoso@email.com",
        endereco="Rua Horizonte, 606",
        motivo_entrada="Dor de cabeça",
        descricao_sintomas="Enxaqueca frequente",
        alergias="Nenhuma",
        condicoes_preexistentes="Hipertensão",
        peso_kg=80,
        altura_cm=177,
        tipo_sanguineo="O+"
    ),
    Paciente(
        nome="Bruna Santos",
        data_nascimento=date(1998, 8, 8),
        sexo="Feminino",
        cpf="000.000.000-00",
        telefone="48900000000",
        email="bruna.santos@email.com",
        endereco="Av. Flor, 707",
        motivo_entrada="Gripe",
        descricao_sintomas="Febre, tosse e dor de garganta",
        alergias="Nenhuma",
        condicoes_preexistentes="Asma",
        peso_kg=60,
        altura_cm=165,
        tipo_sanguineo="A-"
    )
]
        db.session.add_all(pacientes)
        db.session.commit()

        # --- Associar pacientes a leitos ---
        for i, paciente in enumerate(pacientes):
            if i < len(leitos):
                leitos[i].paciente = paciente
        db.session.commit()

        # --- Criar dosagens ---
        dosagens = [
            Dosagem(paciente=pacientes[0], medicamento=med1, quantidade_mg=500, frequencia_horas=8),
            Dosagem(paciente=pacientes[1], medicamento=med2, quantidade_mg=400, frequencia_horas=6),
            Dosagem(paciente=pacientes[2], medicamento=med3, quantidade_mg=20, frequencia_horas=24),
            Dosagem(paciente=pacientes[3], medicamento=med4, quantidade_mg=1000, frequencia_horas=12),
            Dosagem(paciente=pacientes[4], medicamento=med5, quantidade_mg=750, frequencia_horas=8),
        ]
        db.session.add_all(dosagens)
        db.session.commit()

        # --- Criar recomendações ---
        rec1 = Recomendacao(paciente=pacientes[0], medico=medico1, descricao="Tomar o medicamento após refeições", prioridade="Alta")
        rec2 = Recomendacao(paciente=pacientes[1], medico=medico2, descricao="Repouso absoluto por 3 dias", prioridade="Normal")
        rec3 = Recomendacao(paciente=pacientes[2], medico=medico1, descricao="Acompanhamento diário", prioridade="Alta")
        db.session.add_all([rec1, rec2, rec3])
        db.session.commit()

        print("Seed concluído com sucesso!")

if __name__ == "__main__":
    seed_hospital()
